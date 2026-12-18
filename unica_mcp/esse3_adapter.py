"""Offline-only interoperability experiment for the historical Esse3Api schema.

No HTTP, credentials, personal identifiers or claims of live API support.
A future authorized transport can feed validated responses to these functions.
"""
from datetime import datetime
import math
from typing import Any

class SchemaError(ValueError):
    """The supplied payload does not match the supported historical schema."""

def _number(value: Any, label: str, *, integer: bool = False) -> int | float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise SchemaError(f"{label}: expected a number")
    if not math.isfinite(value) or value < 0 or (integer and value != int(value)):
        raise SchemaError(f"{label}: invalid number")
    return int(value) if integer else value

def _string(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > 500:
        raise SchemaError(f"{label}: expected nonempty text (max 500 characters)")
    return value.strip()

def _optional_date(value: Any) -> str | None:
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        raise SchemaError("date: expected text")
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise SchemaError("date: unsupported format")

def normalize_libretto(payload: Any) -> list[dict[str, Any]]:
    """Map only the necessary fields from historical libretto rows.

    This is not a live API call. Unknown grades, dates and outcomes are not invented.
    """
    if not isinstance(payload, list) or len(payload) > 5000:
        raise SchemaError("libretto: expected a list of at most 5000 rows")
    output = []
    for row in payload:
        if not isinstance(row, dict):
            raise SchemaError("libretto: expected object rows")
        outcome = row.get("esito")
        if outcome is None:
            outcome = {}
        if not isinstance(outcome, dict):
            raise SchemaError("esito: expected object")
        grade = outcome.get("voto")
        if grade is not None:
            grade = _number(grade, "voto", integer=True)
            if grade > 30:
                raise SchemaError("voto: outside the 0–30 scale")
        honors = outcome.get("lodeFlg")
        if honors not in (None, 0, 1, False, True):
            raise SchemaError("lodeFlg: unsupported value")
        if honors and grade != 30:
            raise SchemaError("lodeFlg: requires grade 30")
        output.append({
            "course_code": _string(row.get("adCod"), "adCod"),
            "course_name": _string(row.get("adDes"), "adDes"),
            "credits": _number(row.get("peso"), "peso"),
            "status_label": _string(row.get("statoDes"), "statoDes"),
            "grade": grade,
            "honors": None if honors is None else bool(honors),
            "exam_date": _optional_date(outcome.get("dataEsa")),
        })
    return output

def normalize_fee_status(payload: Any) -> dict[str, Any]:
    """Normalize historical fee-status fields; never initiate or infer payments."""
    if not isinstance(payload, dict):
        raise SchemaError("fee status: expected object")
    amount = payload.get("importoDovuto")
    if amount is not None:
        amount = _number(amount, "importoDovuto")
    signal = payload.get("semaforo")
    if signal is not None:
        signal = _string(signal, "semaforo")
    return {"amount_due_reported": amount, "status_reported": signal,
            "is_live": False, "payment_action_supported": False}
