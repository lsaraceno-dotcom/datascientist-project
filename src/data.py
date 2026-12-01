"""Download original survey files without committing respondent data."""
from pathlib import Path
import os
import tempfile
import urllib.request
import pandas as pd
from src.catalog import FIELDS

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
BASE_URL = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/2026/"
BASE_URL_2025 = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/2025/"

def ensure_file(name: str, *, data_dir=DATA_DIR, base_url=BASE_URL) -> Path:
    data_dir.mkdir(parents=True, exist_ok=True)
    target = data_dir / name
    if target.exists() and target.stat().st_size > 1000:
        return target
    fd, temporary = tempfile.mkstemp(dir=data_dir, suffix=".part")
    try:
        with os.fdopen(fd, "wb") as output:
            with urllib.request.urlopen(base_url + name, timeout=180) as response:
                while chunk := response.read(1024 * 1024):
                    output.write(chunk)
        if Path(temporary).stat().st_size < 1000:
            raise ValueError("Download is too small: it may be a Git LFS pointer.")
        os.replace(temporary, target)
    finally:
        Path(temporary).unlink(missing_ok=True)
    return target

def load_2025_learning():
    path = ensure_file("results.csv", data_dir=DATA_DIR / "2025", base_url=BASE_URL_2025)
    return pd.read_csv(path, usecols=["Country", "LearnCodeAI"], dtype="string")

def load_data():
    schema = pd.read_csv(ensure_file("survey_results_schema.csv")).fillna("")
    frame = pd.read_csv(ensure_file("survey_results_public.csv"), usecols=FIELDS, dtype="string")
    if frame.ResponseId.isna().any() or frame.ResponseId.duplicated().any():
        raise ValueError("ResponseId must be present and unique.")
    frame["Experience"] = pd.cut(pd.to_numeric(frame.WorkExp, errors="coerce"),
                                 [-1, 2, 5, 10, 20, float("inf")],
                                 labels=["0–2 years", "3–5 years", "6–10 years", "11–20 years", "21+ years"])
    frame["Experience"] = frame.Experience.astype("string").fillna("Unknown")
    return frame, schema

if __name__ == "__main__":
    data, schema = load_data()
    print(f"Loaded {len(data):,} responses and {len(schema):,} schema entries for 2026.")
