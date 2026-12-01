"""Reproducible aggregate exploration; run from the repository root."""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data import load_data, DATA_DIR
from src.analysis import population, distribution, share
from src.catalog import CODING_AI

def main():
    frame, schema = load_data()
    cohort = population(frame)
    print(f"2026 | all respondents N={len(frame):,} | French primary-job coders N={len(cohort):,}")
    print(f"French IT-services primary-job coders N={len(population(frame, services=True)):,}")
    for name in ["survey_results_public.csv", "survey_results_schema.csv"]:
        print(name, hashlib.file_digest(open(DATA_DIR / name, "rb"), "sha256").hexdigest())
    for field in ["AISelect", "AITrust", "LearnAI", "AICodeAgentHaveWorkedWith", "AIWorkCurrentlyUse", "AIWorkNext"]:
        row = schema.loc[schema.column.eq(field)].iloc[0]
        table, n = distribution(cohort, field, "semicolon-separated" in row.transformation)
        print(f"\n2026 | France | primary-job coders | {field} | cohort N={len(cohort)} | answered N={n}")
        print(table.head(8).to_string(index=False))

if __name__ == "__main__":
    main()
