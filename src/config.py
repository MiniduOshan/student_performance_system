from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
CHART_DIR = OUTPUT_DIR / "charts"

INPUT_FILE = DATA_DIR / "students.csv"
CLEANED_FILE = OUTPUT_DIR / "cleaned_students.csv"
REPORT_FILE = OUTPUT_DIR / "summary_report.txt"

REQUIRED_COLUMNS = ["Student", "Math", "Science", "English"]
SUBJECT_COLUMNS = ["Math", "Science", "English"]