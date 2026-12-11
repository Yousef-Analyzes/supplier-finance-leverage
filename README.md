# When Supplier Finance Changes the Leverage Picture

This case study uses five US companies' 10-K disclosures under ASU 2022-04 to examine how supplier finance affects net debt/EBITDA.

## Question

Which company's net debt/EBITDA changes most when its disclosed supplier-finance obligations are treated as debt? Do its contract terms support that treatment?

## Answer

Genuine Parts changes most. Its net debt/EBITDA rises by 2.13 turns, from 2.88x to 5.01x. The strongest debt-like feature in the sample is its parent's guarantee of subsidiaries' payments to participating banks. However, the 30–360-day payment terms apply to the majority of Genuine Parts' suppliers and are agreed whether or not a supplier joins the program. The case for full reclassification is therefore moderate, not conclusive.

![Baseline vs scenario leverage](leverage-baseline-vs-scenario.png)

| Rank | Issuer | Fiscal year-end | Supplier-finance balance | Debt | Cash | EBITDA proxy | Baseline | Scenario | Change (turns) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Genuine Parts | 31 Dec 2025 | 3,190.8 | 4,795.8 | 477.2 | 1,498.7 | 2.88x | 5.01x | +2.13 |
| 2 | Mondelez | 31 Dec 2025 | 3,562.0 | 21,205.0 | 2,125.0 | 4,906.0 | 3.89x | 4.62x | +0.73 |
| 3 | Walmart | 31 Jan 2026 | 5,989.0 | 51,523.0 | 10,727.0 | 44,028.0 | 0.93x | 1.06x | +0.14 |
| 4 | Cigna | 31 Dec 2025 | 1,602.0 | 31,463.0 | 7,676.0 | 11,975.0 | 1.99x | 2.12x | +0.13 |
| 5 | AT&T | 31 Dec 2025 | 3,090.0 | 136,100.0 | 18,234.0 | 45,048.0 | 2.62x | 2.69x | +0.07 |

USD millions. All ratios are analyst calculations, not company-reported metrics. Ranks 3 and 4 are 0.002 turns apart.

## Method

- **Sample:** five issuers selected from supplier-finance disclosures. AT&T's 10-K balance was verified in its filing note and later tagged in its 10-Q. Each row uses the issuer's own 10-K for the fiscal year shown.
- **Debt:** interest-bearing borrowings plus disclosed finance leases, counted once whether they are embedded in debt lines or presented separately (as Walmart's are). Operating leases are excluded. Each company's debt lines are listed and reconciled on the `Debt inputs` tab.
- **Cash:** cash and cash equivalents.
- **EBITDA proxy:** GAAP operating income + depreciation and amortization (D&A). Genuine Parts does not print an operating-income line, so it is calculated as gross profit minus total operating expenses.
- **Scenario:** the supplier-finance balance is added to debt. None of the five companies already includes it in debt (all record it in payables), so the full balance is added. Cash and EBITDA are held constant.
- **Increase in turns** = balance ÷ EBITDA. Debt and cash therefore affect the ratio levels, but not the ranking.
- **Verification:** each input was read from the 10-K and typed into the `Input audit` tab with its statement or note. A formula checks it against the value used in `Leverage`; all 35 inputs tie. A separate check confirms that each change equals balance ÷ EBITDA.

## Worked calculation: Genuine Parts (USD millions)

- Net debt = 4,795.751 − 477.179 = 4,318.572
- EBITDA proxy = 960.651 + 538.023 = 1,498.674 (operating income = 8,940.698 − 7,980.047)
- Baseline = 4,318.572 ÷ 1,498.674 = **2.8816x**
- Scenario = (4,318.572 + 3,190.836) ÷ 1,498.674 = **5.0107x**
- Increase = 2.1291 turns, equal to 3,190.836 ÷ 1,498.674

## What the contracts establish

| Issuer | Payment terms disclosed | Guarantees / other terms | Persuasiveness of debt treatment |
|---|---|---|---|
| Genuine Parts | 30–360 days with the majority of suppliers; commercial terms agreed regardless of participation | No guarantee of third-party performance; the parent guarantees its subsidiaries' payment to the banks for the applicable invoices | Moderate (strongest features in the sample) |
| Mondelez | 30–180 days with a majority of suppliers | Says it extended supplier payment terms over several years; no guarantees | Moderate |
| Walmart | Generally 30–90 days; pays the bank on the invoice due date | Guarantees not disclosed | Weak |
| Cigna | Generally paid within one month of invoice | No guarantees or pledged assets; mostly one supplier | Weak |
| AT&T | Generally within 90 days of invoice; program does not change contracted payment cycles | No pledged assets or guarantees | Weak (supplier financing program) |

**Payment timing and cash flow.** All five filings say participation does not change the company's payment terms or amounts due. None shows that withdrawing a program would bring the company's payments forward, so the cash effect of withdrawal is not measured here. The outstanding balance is not an automatic cash outflow, and it is not a reduction in annual free cash flow.

**AT&T's other arrangements.** The supplier financing program is AT&T's least debt-like arrangement. Note 22 also discloses direct supplier financing of $6,901m, which extends handset payment terms by generally 90 days at AT&T's cost (+0.15 turns), and vendor financing of $1,837m (+0.04 turns). Including all three would move AT&T from 5th to 3rd. These arrangements sit in sensitivities; the base case uses only the supplier financing program, the balance AT&T reports as its supplier finance program obligation.

## Sensitivities

| Test | Turns added | Base case |
|---|---|---|
| Genuine Parts, restructuring costs ($253.961m) added back to EBITDA | +1.82 | +2.13 |
| Genuine Parts, 31 Dec 2025 balance as restated in the Q3 2026 10-Q (3,129.794) | +2.09 | +2.13 |
| Mondelez, FY2024 EBITDA (6,345 + 1,302) | +0.47 | +0.73 |
| Cigna, net investment income ($1,046m) excluded from EBITDA | +0.15 | +0.13 |
| AT&T, direct supplier financing | +0.15 | +0.07 |
| AT&T, vendor financing | +0.04 | +0.07 |
| AT&T, supplier financing program plus both other arrangements | +0.26 | +0.07 |

Genuine Parts stays first and Mondelez second in every test. Walmart and Cigna swap places if Cigna's investment income is excluded.

## Strongest objection to the ranking

The balances would exist as ordinary trade payables even without the programs. Only the stretch beyond normal industry terms is debt-like, so adding the full balance overstates the effect. The ranking also depends on the denominator: Genuine Parts' 2025 operating income absorbs restructuring costs, and Mondelez's operating income fell 44.1% from 2024. A credit analyst would want each company's terms compared with industry norms before treating any of these balances as borrowing.

## Limitations

- Five companies, one fiscal year each: an illustrative sample, not a market estimate.
- GAAP operating income is used without adjustments. Management-adjusted EBITDA would give different ratios.
- D&A totals for Mondelez and Cigna come from the cash-flow statement. That all of it sits within operating income is assumed, not separately stated.
- Genuine Parts' 2026 10-Qs restate the 31 Dec 2025 balance at 3,129.8–3,142.7 without explanation. The 10-K value is used and the alternative is shown above.
- AT&T's 10-K carries no supplier-finance XBRL tag; the note value (3,090) matches later 10-Q tags.
- No filing separates invoices eligible for early payment from invoices actually financed.

## Files

- `supplier-finance-leverage.xlsx`: tabs `Leverage`, `Input audit`, `Evidence`, `Debt inputs`, `Sensitivities` and `Notes`, with live formulas and filing links
- `leverage-baseline-vs-scenario.png`: the chart above
- `data/filing_inputs.csv`: the seven numerical inputs per company used in the Python calculation (USD millions); transcribed from the workbook, whose `Input audit` tab records filing references
- `analyze.py`: recalculates the five ratios using only the Python standard library and checks its inputs and results against the saved Excel values
- `results/leverage_results.csv`: ranked output generated by `analyze.py`
- `README.md`: this file

## Reproduce the calculation

Install Python 3.10 or newer, download this repository, open a terminal in its folder and run:

```text
python analyze.py
```

The program reads `data/filing_inputs.csv`, calculates EBITDA as operating income plus D&A, and compares baseline `(debt - cash) / EBITDA` with `(debt + supplier-finance balance - cash) / EBITDA`. It checks all five rows against the saved values in the Excel workbook and writes `results/leverage_results.csv`. If a CSV input or calculated ratio disagrees with the workbook, it stops with an error. No extra packages or network access are needed.

The script repeats the arithmetic using figures entered from the filings. It does not download SEC data or independently verify the figures against the filings. For source lines, period conventions, contract terms and judgment calls, use the workbook's `Input audit`, `Evidence` and `Debt inputs` tabs. The script does not model a cash-flow hit from withdrawal of a program.

## Sources

- [Genuine Parts Company, Form 10-K, FY2025](https://www.sec.gov/Archives/edgar/data/40987/000004098726000003/gpc-20251231.htm): Note 7; balance sheet; income statement
- [Mondelēz International, Form 10-K, FY2025](https://www.sec.gov/Archives/edgar/data/1103982/000162828026005345/mdlz-20251231.htm): Note 1 (Supply Chain Financing); Leases note; statements
- [Walmart Inc., Form 10-K, fiscal year ended 31 Jan 2026](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm): Note 1 (Supplier Financing Program Obligations); statements
- [The Cigna Group, Form 10-K, FY2025](https://www.sec.gov/Archives/edgar/data/1739940/000173994026000006/ci-20251231.htm): Note 4; Note 7 (Debt); statements
- [AT&T Inc., Form 10-K, FY2025](https://www.sec.gov/Archives/edgar/data/732717/000073271726000120/t-20251231.htm): Note 22; Note 23; Leases note; statements
- [SEC XBRL frames endpoint, supplier-finance tag, CY2025 year-end](https://data.sec.gov/api/xbrl/frames/us-gaap/SupplierFinanceProgramObligation/USD/CY2025Q4I.json), plus the companyfacts and companyconcept endpoints

Figures were read from the filings on 8 December 2026. This is a student portfolio analysis, not investment or credit advice.
