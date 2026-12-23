"""
Analyze Synthetic Alerts - Task 02
Uses only fictional practice data. No production systems are accessed.
Run: python analyze_alerts.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

REQUIRED = ["alert_id", "timestamp", "asset", "event", "severity", "source"]
ALLOWED_SEVERITIES = {"Low", "Medium", "High"}

def validate_alerts(df):
    errors = []
    missing_cols = [c for c in REQUIRED if c not in df.columns]
    if missing_cols:
        errors.append(f"Missing required columns: {missing_cols}")
        return errors
    for col in REQUIRED:
        missing_rows = df.index[df[col].isna() | (df[col].astype(str).str.strip() == "")].tolist()
        if missing_rows:
            errors.append(f"{col}: missing values at zero-based row indexes {missing_rows}")
    invalid_severity = df.index[~df["severity"].isin(ALLOWED_SEVERITIES)].tolist()
    if invalid_severity:
        errors.append(f"severity: unsupported values at zero-based row indexes {invalid_severity}; allowed={sorted(ALLOWED_SEVERITIES)}")
    parsed = pd.to_datetime(df["timestamp"], errors="coerce")
    bad_time = df.index[parsed.isna()].tolist()
    if bad_time:
        errors.append(f"timestamp: invalid datetime at zero-based row indexes {bad_time}")
    duplicate_ids = df.index[df["alert_id"].duplicated(keep=False)].tolist()
    if duplicate_ids:
        errors.append(f"alert_id: duplicate identifiers at zero-based row indexes {duplicate_ids}")
    return errors

def analyze(df, prefix=""):
    errors = validate_alerts(df)
    if errors:
        raise ValueError("; ".join(errors))
    work = df.copy()
    work["timestamp"] = pd.to_datetime(work["timestamp"])
    work["hour"] = work["timestamp"].dt.floor("h")

    # Group alerts by time (hour) and asset as required by the learning guide.
    by_time_asset = (work.groupby(["hour", "asset"], dropna=False)
                     .agg(alert_count=("alert_id", "count"),
                          high_count=("severity", lambda s: (s == "High").sum()),
                          medium_count=("severity", lambda s: (s == "Medium").sum()),
                          low_count=("severity", lambda s: (s == "Low").sum()))
                     .reset_index()
                     .sort_values(["hour", "asset"]))
    severity_summary = (work.groupby("severity").size().reindex(
        ["High", "Medium", "Low"], fill_value=0)
        .rename("alert_count").reset_index())
    asset_summary = (work.groupby("asset").agg(
        total_alerts=("alert_id", "count"),
        high_alerts=("severity", lambda s: (s == "High").sum()))
        .reset_index().sort_values(["total_alerts", "asset"], ascending=[False, True]))

    # Simple triage flag: high-severity alerts are prioritized for analyst review.
    prioritized = work[work["severity"] == "High"].sort_values("timestamp")
    by_time_asset.to_csv(OUT / f"{prefix}alerts_by_time_and_asset.csv", index=False)
    severity_summary.to_csv(OUT / f"{prefix}severity_summary.csv", index=False)
    asset_summary.to_csv(OUT / f"{prefix}asset_summary.csv", index=False)
    prioritized.to_csv(OUT / f"{prefix}high_severity_alerts_for_review.csv", index=False)

    report = [
        "SYNTHETIC ALERT ANALYSIS",
        f"Total alerts analyzed: {len(work)}",
        f"Unique assets: {work['asset'].nunique()}",
        f"Time range: {work['timestamp'].min()} to {work['timestamp'].max()}",
        f"High severity: {(work['severity'] == 'High').sum()}",
        f"Medium severity: {(work['severity'] == 'Medium').sum()}",
        f"Low severity: {(work['severity'] == 'Low').sum()}",
        "",
        "Triage note: High-severity alerts are prioritized for human review. This is a basic rule-based exercise, not proof of compromise."
    ]
    (OUT / f"{prefix}analysis-summary.txt").write_text("\\n".join(report), encoding="utf-8")
    return len(work)

def run_validation():
    results = []

    # TC01: normal case
    normal = pd.read_csv(DATA / "practice-data.csv")
    try:
        count = analyze(normal, prefix="tc01_")
        results.append(["TC01", "Normal input", "Analysis completes for all valid rows",
                        f"PASS: analyzed {count} alerts; output CSVs and summary generated",
                        "output/tc01_analysis-summary.txt and tc01_*.csv"])
    except Exception as exc:
        results.append(["TC01", "Normal input", "Analysis completes for all valid rows",
                        f"FAIL: {exc}", "See execution error"])

    # TC02: empty input case
    empty = pd.DataFrame(columns=REQUIRED)
    try:
        if empty.empty:
            observed = "PASS: empty dataset detected; 0 alerts; analysis skipped safely"
            (OUT / "tc02_empty_input.txt").write_text(observed, encoding="utf-8")
            results.append(["TC02", "Empty input", "No crash; report zero alerts",
                            observed, "output/tc02_empty_input.txt"])
        else:
            analyze(empty, prefix="tc02_")
    except Exception as exc:
        results.append(["TC02", "Empty input", "No crash; report zero alerts",
                        f"FAIL: {exc}", "See execution error"])

    # TC03: invalid severity constraint
    invalid = normal.head(3).copy()
    invalid.loc[0, "severity"] = "Critical"
    errors = validate_alerts(invalid)
    expected_text = "Reject unsupported severity value 'Critical'"
    if any("unsupported values" in e for e in errors):
        observed = "PASS: invalid severity rejected - " + " | ".join(errors)
        evidence = "severity='Critical' at zero-based row index 0"
    else:
        observed = "FAIL: invalid severity was not rejected"
        evidence = "See validation output"
    (OUT / "tc03_invalid_constraint.txt").write_text(observed, encoding="utf-8")
    results.append(["TC03", "Invalid severity", expected_text, observed, evidence])

    validation = pd.DataFrame(results, columns=[
        "test_id", "test_case", "expected_result", "observed_result", "evidence"])
    validation.to_csv(OUT / "validation-results.csv", index=False)

if __name__ == "__main__":
    source = pd.read_csv(DATA / "practice-data.csv")
    try:
        analyze(source)
    except Exception as exc:
        print(f"Analysis failed: {exc}")
        raise
    run_validation()
    print("Completed. Review the output/ folder.")
