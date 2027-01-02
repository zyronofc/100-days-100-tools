# 100 Days, 100 Tools

One small, working tool every day for procurement, construction billing and project control.

<picture>
  <source media="(max-width: 767px)" srcset="assets/progress-compact.svg">
  <img alt="Progress: day 9 of 100" src="assets/progress-wide.svg" width="100%">
</picture>

| Day | Tool | What it does | Area |
|---:|---|---|---|
| 1 | [Three-Way Invoice Match](day-001-three-way-match/) | Matches vendor invoices with the PO and goods receipt, and works out what is safe to pay | Accounts payable |
| 2 | [Site Material Reconciliation](day-002-material-reconciliation/) | Compares cement and steel used on site with what the work should have needed, and prices the excess | Site control |
| 3 | [Price Escalation Calculator](day-003-price-escalation/) | Works out price adjustment on running bills from index movements | Contracts |
| 4 | [MSME Payment Tracker](day-004-msme-payment-tracker/) | Finds small-vendor invoices past the 45-day limit and estimates the interest due | Accounts payable |
| 5 | [Rate Analysis Builder](day-005-rate-analysis/) | Builds a unit rate from material, labour and machinery, and compares it with a quote | Estimation |
| 6 | [Bar Bending Schedule](day-006-bar-bending-schedule/) | Turns bar shapes into cutting lengths and steel weight by diameter | Quantity surveying |
| 7 | [Landed Cost Comparison](day-007-landed-cost-comparison/) | Compares quotations on true landed cost, including freight, tax credit and credit period | Sourcing |
| 8 | [Steel Cutting Optimiser](day-008-steel-cutting-optimiser/) | Plans cuts from 12 m bars to reduce offcut waste | Quantity surveying |
| 9 | [Reorder Point Planner](day-009-reorder-point/) | Sets reorder level and safety stock from usage and lead time | Inventory |

## Try one

You only need Python 3.10 or newer. Every tool runs on its own sample data with nothing to install:

```bash
git clone https://github.com/zyronofc/100-days-100-tools.git
cd 100-days-100-tools/day-009-reorder-point
python reorder_point.py
```

Each folder has the tool, sample CSV files, tests and a short README. To run all the tests, use `pip install pytest` and then `pytest`.

All vendors, projects and figures are made up for demonstration.

## About

Built by **Darshan Harish Bhandary**, Procurement Analyst in Bengaluru. More work: [portfolio](https://zyronofc.pages.dev) · [LinkedIn](https://www.linkedin.com/in/zyronofc) · [GitHub](https://github.com/zyronofc)
