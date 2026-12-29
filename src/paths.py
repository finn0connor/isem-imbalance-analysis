import os
from pathlib import Path

# The data is not part of this repo. Its folder is found from:
# 1) the THESIS_DATA environment variable, if set (setup.bat does this)
# 2) the default OneDrive location below
DEFAULT = (Path.home() / "OneDrive - Trinity College Dublin" / "5th Year"
           / "MAI Project" / "thesis-data")


def find_data_dir():
    path = Path(os.environ.get("THESIS_DATA") or DEFAULT)
    if not path.exists():
        raise FileNotFoundError(
            f"Data folder not found at {path}. Set the THESIS_DATA environment variable "
            "to its full path (setup.bat does this)."
        )
    return path


DATA_DIR = find_data_dir()
RAW_5MIN_DIR = DATA_DIR / "individual_csvs" / "5_min"   # 5 minute imbalance pricing and ranked sets
PROCESSED_DIR = DATA_DIR / "processed"                  # master.parquet
