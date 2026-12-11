"""Recalculate the five-company supplier-finance leverage scenario.

Run from the repository root with: python analyze.py
No third-party packages or internet connection are required.
"""

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent
INPUTS = ROOT / "data" / "filing_inputs.csv"
WORKBOOK = ROOT / "supplier-finance-leverage.xlsx"
OUTPUT = ROOT / "results" / "leverage_results.csv"

# The workbook's Leverage tab is sheet1.xml. Its five company rows are 6–10.
# Cached results are checked, not recalculated by this script.
XML_NS = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
FIELDS = (
    "supplier_finance_balance", "already_in_debt", "debt", "cash",
    "operating_income", "depreciation_amortization", "accounts_payable",
)
WORKBOOK_COLUMNS = {
    "supplier_finance_balance": "F", "already_in_debt": "G", "debt": "I",
    "cash": "J", "operating_income": "K", "depreciation_amortization": "L",
    "accounts_payable": "P",
}
TOLERANCE = Decimal("0.00000001")


def number(value, description):
    try:
        result = Decimal(value)
    except (InvalidOperation, TypeError) as exc:
        raise ValueError(f"Invalid {description}: {value!r}") from exc
    if not result.is_finite():
        raise ValueError(f"Non-finite {description}: {value!r}")
    return result


def workbook_cells():
    """Read values saved in Excel, including cached formula results."""
    with ZipFile(WORKBOOK) as archive:
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    return {
        cell.get("r"): cell.findtext("x:v", namespaces=XML_NS)
        for cell in sheet.findall(".//x:sheetData/x:row/x:c", XML_NS)
    }


def check_close(actual, expected, label):
    if expected is None or abs(actual - number(expected, label)) > TOLERANCE:
        raise ValueError(f"{label} differs from the saved workbook: {actual} vs {expected}")


def calculate():
    saved = workbook_cells()
    with INPUTS.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["issuer", "fiscal_year_end", *FIELDS]:
            raise ValueError("Unexpected input columns; check filing_inputs.csv")
        rows = list(reader)
    if len(rows) != 5 or len({row["issuer"] for row in rows}) != 5:
        raise ValueError("Expected exactly five distinct companies")

    results = []
    for index, row in enumerate(rows, start=6):
        issuer = row["issuer"]
        values = {field: number(row[field], f"{issuer} {field}") for field in FIELDS}
        for field, column in WORKBOOK_COLUMNS.items():
            check_close(values[field], saved.get(f"{column}{index}"), f"{issuer} {field}")

        balance = values["supplier_finance_balance"]
        added = balance - values["already_in_debt"]
        ebitda = values["operating_income"] + values["depreciation_amortization"]
        if balance < 0 or added < 0 or ebitda <= 0 or values["accounts_payable"] <= 0:
            raise ValueError(f"Invalid balance, EBITDA or accounts payable for {issuer}")
        baseline = (values["debt"] - values["cash"]) / ebitda
        scenario = (values["debt"] + added - values["cash"]) / ebitda
        change = scenario - baseline
        for column, result in (("D", baseline), ("E", scenario), ("C", change)):
            check_close(result, saved.get(f"{column}{index}"), f"{issuer} {column}{index}")

        results.append({
            "issuer": issuer,
            "fiscal_year_end": row["fiscal_year_end"],
            "supplier_finance_balance_usd_m": balance,
            "ebitda_proxy_usd_m": ebitda,
            "baseline_net_debt_ebitda": baseline,
            "scenario_net_debt_ebitda": scenario,
            "change_in_turns": change,
            "supplier_finance_share_of_ap": balance / values["accounts_payable"],
        })
    return sorted(results, key=lambda result: result["change_in_turns"], reverse=True)


def main():
    results = calculate()  # Refuse to write output if any input or ratio disagrees with Excel.
    OUTPUT.parent.mkdir(exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["rank", *results[0].keys()])
        writer.writeheader()
        for rank, row in enumerate(results, start=1):
            formatted = {
                key: (f"{value:.6f}" if isinstance(value, Decimal) else value)
                for key, value in row.items()
            }
            writer.writerow({"rank": rank, **formatted})
            print(f"{rank}. {row['issuer']}: {row['baseline_net_debt_ebitda']:.2f}x "
                  f"-> {row['scenario_net_debt_ebitda']:.2f}x "
                  f"(+{row['change_in_turns']:.2f} turns)")
    print(f"Saved {OUTPUT.relative_to(ROOT)}; all five rows match the workbook.")


if __name__ == "__main__":
    main()
