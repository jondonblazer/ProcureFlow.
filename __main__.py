"""Command-line entry point for ProcureFlow."""
import argparse
from datetime import date
from .tracker import generate_report

def main():
    parser = argparse.ArgumentParser(description="Generate purchase order follow-up report")
    parser.add_argument("--input", required=True, help="Input CSV path")
    parser.add_argument("--output", default="follow_up_report.csv", help="Output CSV path")
    parser.add_argument("--as-of", type=date.fromisoformat, default=None, help="Reference date YYYY-MM-DD")
    args = parser.parse_args()
    try:
        count = generate_report(args.input, args.output, args.as_of or date.today())
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print(f"Created {args.output} with {count} follow-up order(s).")

if __name__ == "__main__":
    main()
