"""Read purchase orders and produce supplier follow-up reports."""
import csv
from datetime import date
from pathlib import Path

FIELDS = ["po_number", "supplier", "delivery_date", "status", "acknowledged", "buyer_email"]
OUTPUT_FIELDS = FIELDS + ["days_until_due", "delivery_flag", "follow_up_reason"]

def generate_report(input_path: str, output_path: str, as_of: date) -> int:
    """Create follow-up CSV and return number of actionable orders."""
    with Path(input_path).open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            raise ValueError("Input CSV is empty")
        missing = set(FIELDS[:-1]) - set(reader.fieldnames)
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
        results = []
        seen = set()
        for row_number, row in enumerate(reader, start=2):
            po = (row.get("po_number") or "").strip()
            supplier = (row.get("supplier") or "").strip()
            if not po or not supplier:
                raise ValueError(f"Row {row_number}: PO number and supplier are required")
            if po in seen:
                raise ValueError(f"Row {row_number}: duplicate PO number {po}")
            seen.add(po)
            status = (row.get("status") or "").strip().lower()
            acknowledged = (row.get("acknowledged") or "").strip().lower()
            if status not in {"open", "closed", "cancelled"}:
                raise ValueError(f"Row {row_number}: invalid status")
            if acknowledged not in {"yes", "no"}:
                raise ValueError(f"Row {row_number}: acknowledged must be Yes or No")
            try:
                due = date.fromisoformat((row.get("delivery_date") or "").strip())
            except ValueError as exc:
                raise ValueError(f"Row {row_number}: invalid delivery_date; use YYYY-MM-DD") from exc
            if status != "open":
                continue
            days = (due - as_of).days
            flag = "Overdue" if days < 0 else "Due soon" if days <= 7 else "On track"
            reasons = []
            if flag != "On track":
                reasons.append(flag)
            if acknowledged == "no":
                reasons.append("Acknowledgement missing")
            if not reasons:
                continue
            clean = {field: (row.get(field) or "").strip() for field in FIELDS}
            clean.update(days_until_due=days, delivery_flag=flag, follow_up_reason="; ".join(reasons))
            results.append(clean)
    with Path(output_path).open("w", newline="", encoding="utf-8-sig") as destination:
        writer = csv.DictWriter(destination, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(results)
    return len(results)
