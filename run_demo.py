from pathlib import Path
import json, sys
from bounded_tools import load_cases, get_case, classify_request, search_cases

ROOT = Path(__file__).resolve().parents[1]
cases = load_cases(ROOT / "input" / "practice-data.csv")

print("DEMO 1 — read-only lookup")
print(json.dumps(get_case(cases, "CASE-0001"), indent=2))
print("\nDEMO 2 — policy classification")
print(json.dumps(classify_request(cases[1]), indent=2))
print("\nDEMO 3 — read-only search")
print(json.dumps(search_cases(cases, intent="password reset"), indent=2))
