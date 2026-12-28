# ProcureFlow

**Open-source purchase order tracking and supplier follow-up toolkit.**

ProcureFlow v0.1 reads a CSV of purchase orders, classifies delivery status, and creates an actionable supplier follow-up CSV report. It is designed as a starting point for procurement professionals and developers.

## Features
- Identify overdue and due-soon open purchase orders
- Flag orders without supplier acknowledgement
- Exclude closed and cancelled orders from follow-up
- Export a CSV that opens in Excel
- Run using Python 3.10+ with no third-party dependencies

## Quick start

```bash
python -m procureflow --input data/sample_purchase_orders.csv --output follow_up_report.csv --as-of 2026-12-28
```

Omit `--as-of` to use today's date. Open `follow_up_report.csv` in Excel.

## Input CSV format

| Column | Example | Notes |
|---|---|---|
| po_number | PO-1001 | Required, unique |
| supplier | Northstar Components | Required |
| delivery_date | 2026-12-20 | ISO date YYYY-MM-DD |
| status | Open | Open, Closed, Cancelled |
| acknowledged | No | Yes or No |
| buyer_email | buyer@example.com | Optional; informational only |

## Output

Columns: `po_number`, `supplier`, `delivery_date`, `status`, `acknowledged`, `buyer_email`, `days_until_due`, `delivery_flag`, `follow_up_reason`.

An open order is **Overdue** when its delivery date is before the reference date, **Due soon** when it is due in 0 to 7 days, and **On track** otherwise. A missing acknowledgement is flagged independently. Closed and cancelled orders are not included in the report. Orders with no follow-up reason are omitted.

## Testing

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
ProcureFlow/
├── .github/workflows/tests.yml
├── data/sample_purchase_orders.csv
├── procureflow/__init__.py
├── procureflow/__main__.py
├── procureflow/tracker.py
├── tests/test_tracker.py
├── .gitignore
├── LICENSE
└── README.md
```

## Roadmap
- [x] CSV purchase order tracking
- [x] Supplier acknowledgement flags
- [x] Follow-up report export
- [ ] Excel `.xlsx` import/export
- [ ] Supplier performance dashboard
- [ ] Configurable reminders and email drafts
- [ ] Oracle ERP import adapters

## Contributing
Issues and pull requests are welcome. Please avoid uploading real supplier, employee or commercially sensitive data. Sample records in this repository are fictional.

## Licence
MIT. See [LICENSE](LICENSE).

## Status
Early-stage starter project. Not yet a production procurement system or an established open-source community.
