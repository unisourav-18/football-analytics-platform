from pathlib import Path

# Root directory of the project
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# StatsBomb Open Data
STATSBOMB_DIR = RAW_DATA_DIR / "open-data-master" / "data"

# Database
DATABASE_DIR = PROJECT_ROOT / "database"

# Reports
REPORTS_DIR = PROJECT_ROOT / "reports"