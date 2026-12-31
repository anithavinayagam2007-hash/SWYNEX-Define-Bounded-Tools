# Assumptions and Decisions

1. The supplied `practice-data.csv` is the authoritative practice input; it has 24 rows and five fields.
2. `practice-data (1).csv` duplicates the same 24 records and columns, so it is not treated as a second dataset.
3. `data-dictionary.csv` defines `case_id` as a synthetic identifier to preserve as text; other fields are fictional practice values.
4. The three intent/action pairs present in the dataset map to the supplied expected decisions.
5. Role is validated but not used to grant extra permissions because the supplied examples apply the same decision to each role for a given intent/action pair.
6. Unknown combinations default to deny.
7. Missing required fields and unsupported roles are rejected rather than silently repaired.
8. All tools are read-only. Approval is represented as a decision label; no external action is executed.
