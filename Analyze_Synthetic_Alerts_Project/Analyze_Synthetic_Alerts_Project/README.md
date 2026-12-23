# Task 02 - Analyze Synthetic Alerts

## Project purpose
This project completes the learning-guide task by grouping fictional security alerts by time and asset, summarizing severity, and running three validation cases.

## Important data note
The learning guide refers to `practice-data.csv`, `data-dictionary.csv`, and `validation-template.csv`, but those supporting CSVs were not included with the uploaded PDF. Therefore, this project contains a **newly created 24-record synthetic practice dataset** for demonstration. Replace it with the official internship CSVs if your trainer provides them.

## Folder structure
- `data/practice-data.csv` - 24 fictional alert records
- `data/data-dictionary.csv` - definitions and constraints for the six fields
- `data/validation-template.csv` - test-case template
- `analyze_alerts.py` - Python analysis and validation script
- `output/` - generated analysis and validation evidence

## Requirements
- Python 3.9+
- pandas

Install:
```bash
pip install -r requirements.txt
```

Run from this folder:
```bash
python analyze_alerts.py
```

## Analysis performed
1. Validates required columns, missing values, timestamps, unique alert IDs, and allowed severity values.
2. Groups records by hour and asset.
3. Produces severity and asset summaries.
4. Exports high-severity alerts for analyst review.

The high-severity export is a prioritization aid only. It does not establish that an asset is compromised.

## Validation cases
- TC01: normal input with the 24-row dataset.
- TC02: empty input with required headers.
- TC03: invalid severity value (`Critical`) outside the documented allowed values.

See `output/validation-results.csv` for expected results, observed results, and evidence.

## Safety
All records are fictional. Do not use real credentials or personal information. Do not connect this exercise to production systems.
