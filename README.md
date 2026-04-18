# Student Performance System

A Python-based student analytics project with two interfaces:
- A Streamlit dashboard for interactive exploration
- A CLI script for quick console summaries

The system cleans student marks data, computes performance metrics, and visualizes trends across subjects.

## Features

- Data validation for required columns
- Data cleaning pipeline:
  - trims/normalizes student names
  - converts scores to numeric
  - fills missing values with subject means
  - removes duplicates
  - clips marks to the range 0-100
- Derived metrics:
  - `Average`
  - `Total`
  - `Max_Subject`
  - `Min_Subject`
  - `Performance_Level` (Weak, Average, Good, Excellent)
- Summary insights:
  - top student and weakest student
  - best and weakest subject
  - subject statistics (avg/highest/lowest/std dev)
- Visualizations:
  - subject average bar chart
  - student trend lines
  - marks heatmap
  - performance distribution donut chart
  - subject correlation heatmap

## Tech Stack

- Python 3.11+
- pandas, numpy
- matplotlib, seaborn, plotly
- streamlit

## Project Structure

```text
student_performance_system/
├── app.py
├── main.py
├── requirements.txt
├── data/
│   └── students.csv
├── output/
│   ├── cleaned_students.csv
│   ├── summary_report.txt
│   └── charts/
└── src/
    ├── __init__.py
    ├── analyzer.py
    ├── config.py
    ├── logger_setup.py
    ├── style.py
    └── utils.py
```

## Setup

### 1) Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

## Run the App (Streamlit)

```bash
streamlit run app.py
```

If you have multiple Python installations, prefer:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Run the CLI Version

```bash
python main.py
```

This prints:
- cleaned dataset
- subject summary table
- top student
- weakest student

## Input Data Format

The default input file is `data/students.csv`.

Required columns:
- `Student`
- `Math`
- `Science`
- `English`

Example:

```csv
Student,Math,Science,English
Alice,88,91,84
Bob,72,65,70
```

## Configuration

Paths and schema defaults are defined in `src/config.py`:
- `INPUT_FILE`
- `CLEANED_FILE`
- `REPORT_FILE`
- `CHART_DIR`
- `REQUIRED_COLUMNS`
- `SUBJECT_COLUMNS`

## Troubleshooting

- `ModuleNotFoundError`:
  - Ensure your virtual environment is activated.
  - Install dependencies with `pip install -r requirements.txt`.
  - Run Streamlit from the same environment.

- Streamlit starts but looks broken:
  - Hard refresh browser (`Ctrl + F5`).
  - Confirm `src/style.py` is present and unchanged.

## Future Improvements

- Export dashboard charts to files automatically
- Add unit tests for cleaning and metrics
- Add filters by score range and performance level
- Add support for additional subjects
