# Project Report: Analyze Synthetic Alerts

## Objective
To analyze fictional security alerts by grouping them by timestamp and asset, reviewing severity, and validating normal, empty, and invalid-input scenarios.

## Dataset
The included demonstration dataset contains 24 synthetic records and six fields: `alert_id`, `timestamp`, `asset`, `event`, `severity`, and `source`. It is newly generated because the supporting CSVs referenced by the learning guide were not uploaded.

## Method
The Python program validates the schema and values, converts timestamps to datetime, groups alerts by hour and asset, calculates severity counts, and exports high-severity alerts for manual review.

## Outputs
- `alerts_by_time_and_asset.csv`
- `severity_summary.csv`
- `asset_summary.csv`
- `high_severity_alerts_for_review.csv`
- `analysis-summary.txt`
- `validation-results.csv`

## Validation
Three cases are included: normal data, empty input, and an unsupported severity value. Expected and observed outcomes are recorded in `output/validation-results.csv`.

## Conclusion
The demonstration workflow groups synthetic alerts by time and asset and creates summary files to support basic defensive triage. High severity is treated as a review priority, not as proof of an attack or compromise.
