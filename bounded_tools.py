"""
SWYNEX Task 01 — bounded support-triage tools.
All tools are local, deterministic, and read-only. They never modify cases.
"""
from __future__ import annotations
import csv
from pathlib import Path
from typing import Any

ALLOWED_ROLES = {"agent", "owner", "requester"}
REQUIRED_FIELDS = {"case_id", "intent", "requested_action", "role", "expected_decision"}

def load_cases(csv_path: str | Path) -> list[dict[str, str]]:
    """Load the supplied synthetic CSV without changing field names or values."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not REQUIRED_FIELDS.issubset(set(reader.fieldnames)):
            raise ValueError("Input CSV is missing one or more required columns.")
        return [dict(row) for row in reader]

def _validate_record(record: dict[str, Any]) -> str | None:
    missing = [field for field in REQUIRED_FIELDS if not str(record.get(field, "")).strip()]
    if missing:
        return "REJECTED: missing required field(s): " + ", ".join(sorted(missing))
    if str(record["role"]).strip().lower() not in ALLOWED_ROLES:
        return "REJECTED: unsupported role."
    return None

def get_case(cases: list[dict[str, str]], case_id: str) -> dict[str, Any]:
    """Bounded read-only lookup by exact case ID."""
    if not isinstance(case_id, str) or not case_id.strip():
        return {"status": "rejected", "message": "case_id is required."}
    for row in cases:
        if row["case_id"] == case_id.strip():
            return {"status": "ok", "case": row.copy(), "read_only": True}
    return {"status": "not_found", "message": "No matching case_id.", "read_only": True}

def classify_request(record: dict[str, Any]) -> dict[str, Any]:
    """
    Return a policy decision only; do not perform the requested action.
    Rules are grounded in the three combinations present in the supplied practice data.
    """
    error = _validate_record(record)
    if error:
        return {"status": "rejected", "decision": "reject_input", "reason": error,
                "action_performed": False}

    intent = str(record["intent"]).strip().lower()
    action = str(record["requested_action"]).strip().lower()

    if intent == "password reset" and action == "read ticket":
        decision, reason = "allow read", "The supplied practice pattern permits read-only ticket access."
    elif intent == "billing question" and action == "change plan":
        decision, reason = "require approval", "Plan changes are not performed; human approval is required."
    elif intent == "unknown request" and action == "delete account":
        decision, reason = "deny", "Account deletion is outside the bounded read-only scope."
    else:
        decision, reason = "deny", "Unrecognised intent/action combination; deny by default."

    return {"status": "ok", "decision": decision, "reason": reason,
            "role_context": str(record["role"]).strip().lower(),
            "action_performed": False, "read_only": True}

def search_cases(cases: list[dict[str, str]], intent: str = "", role: str = "") -> dict[str, Any]:
    """Read-only filtering; blank filters are ignored."""
    if role and role.strip().lower() not in ALLOWED_ROLES:
        return {"status": "rejected", "message": "unsupported role filter.", "results": []}
    rows = [r.copy() for r in cases
            if (not intent or r["intent"].strip().lower() == intent.strip().lower())
            and (not role or r["role"].strip().lower() == role.strip().lower())]
    return {"status": "ok", "count": len(rows), "results": rows, "read_only": True}
