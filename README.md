# SWYNEX Agentic AI Internship — Task 01
## Define bounded tools

### Deliverables
- `TOOL_CONTRACT.md` — bounded tool definitions, decision rules and approval boundaries.
- `src/bounded_tools.py` — local read-only tool implementation.
- `src/run_demo.py` — reproducible demonstration.
- `input/` — preserved supplied CSV inputs.
- `output/working-output.csv` — all 24 supplied records with the tool's computed decision and comparison.
- `output/validation-results.csv` and `output/completed-validation-template.csv` — validation results.
- `evidence/` — JSON evidence for each validation case.

### Setup and run
Requires Python 3.9 or later. From this folder:
```bash
python src/run_demo.py
```
No API key, credentials, internet connection, or external account is used.

### Input and workflow
The original practice CSV is preserved in `input/`. The program loads it without renaming fields or changing values. Tool decisions are added only in a separate working output file. The duplicate upload `practice-data (1).csv` was byte-content-equivalent in rows/columns to `practice-data.csv`; the canonical original is retained once in the input folder.

### Validation
Four tests were executed:
- T01 normal supplied case → `allow read`.
- T02 missing required field → `reject_input`.
- T03 unsupported role → `reject_input`.
- T04 unsupported intent/action combination → `deny` (default-deny).

See `output/validation-results.csv` and the matching JSON files in `evidence/`.

### Limitations
This is a fictional local simulation. `allow read` is only a returned label; no real ticket is accessed. `require approval` is a boundary label only; no plan change is made. The tools are read-only and do not connect to production systems.
