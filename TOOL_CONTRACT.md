# Tool Contract — Support Triage Agent (Simulated)

## 1. Purpose and scope
This project defines bounded tools for the fictional SWYNEX Task 01 support-triage exercise. Tools inspect supplied synthetic practice records and return a policy decision. They do not execute customer-support actions.

## 2. Input schema
The supplied `practice-data.csv` contains 24 records and these five fields. Field names and values are preserved:
- `case_id` — synthetic identifier; preserve as text.
- `intent` — fictional intent value.
- `requested_action` — fictional requested action.
- `role` — role context (`agent`, `owner`, `requester` in the supplied data).
- `expected_decision` — supplied expected decision label.

## 3. Bounded tool definitions

### Tool A — `get_case(case_id)`
- **Purpose:** Return one exact matching case from the local practice dataset.
- **Input:** Non-empty string `case_id`.
- **Output:** Matching record, `not_found`, or input rejection.
- **Permissions:** Read-only local CSV lookup.
- **Forbidden:** No edits, deletion, account access, credential access, or external requests.

### Tool B — `classify_request(record)`
- **Purpose:** Return a policy label for a supplied record.
- **Input:** One record containing all five required fields.
- **Output:** `allow read`, `require approval`, `deny`, or `reject_input`, with a reason.
- **Permissions:** Local deterministic rule evaluation only.
- **Forbidden:** Does not reset passwords, read an external ticket, change a plan, delete an account, create a ticket, or contact a user.

### Tool C — `search_cases(intent="", role="")`
- **Purpose:** Filter local practice records by optional intent and/or role.
- **Input:** Optional string filters.
- **Output:** Matching synthetic records and count.
- **Permissions:** Read-only local filtering.
- **Forbidden:** No changes to source records and no external data access.

## 4. Decision rules
Rules are based on the combinations represented in the supplied 24-row practice dataset:
1. `password reset` + `read ticket` → `allow read`.
2. `billing question` + `change plan` → `require approval`.
3. `unknown request` + `delete account` → `deny`.
4. Any other intent/action combination → `deny` (default-deny).

The `role` field is retained as context and validated against `agent`, `owner`, and `requester`. The supplied examples show the same expected decision across these roles for each intent/action pattern; therefore this implementation does not infer extra role privileges.

## 5. Approval boundaries
- `allow read` is a decision label only; no real ticket is opened by this project.
- `require approval` means a human must approve before any plan change in a separate authorised system. This project never performs the change.
- `deny` means the requested action is outside the permitted scope.
- Missing required fields or unsupported roles are rejected before classification.
- No tool may write, update, delete, send, purchase, reset, or change external data.

## 6. Assumptions and limitations
- All records are fictional practice data supplied for this exercise.
- CSV field names and units are preserved; no missing values are silently filled.
- Only the three observed intent/action patterns are treated as known patterns.
- Role values are restricted to the three values present in the supplied dataset.
- This is a local rule-based simulation, not a production agent, authentication system, or legal/security policy.
- Human approval is described as a boundary; no approval workflow is implemented.
- `expected_decision` is retained for comparison and is not used to generate the tool decision.

## 7. Reproduction
Run from the project root:
```bash
python src/run_demo.py
```
Python 3.9+ is sufficient; no third-party packages are required for the tools. The CSV output-generation step used pandas during preparation, but runtime tools use only the Python standard library.
