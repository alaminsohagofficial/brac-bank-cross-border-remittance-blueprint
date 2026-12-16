# BRAC Bank PLC. Cross-Border Commercial Inflow & ERQ Blueprint (BDT 10–100 Crore/Month)

A structured compliance, corporate onboarding, and treasury execution repository designed for Bangladeshi software/SaaS, digital platform, and commercial export entities scaling inward remittances from **BDT 10 Crore to BDT 100 Crore per month** (~USD 800k to USD 8M+ monthly) across ~30 countries via **BRAC Bank PLC.'s Corporate & Authorized Dealer (AD) Banking Desk**.

---

## Regulatory Alignment (Bangladesh Bank 2026 Framework)
This repository aligns operational workflows and pre-clearance dossiers with:
- **FEPD-1 Circular No. 26 (July 30, 2026):** Consolidated Foreign Exchange Regulations for Export Trade Transactions (including Software & ITES exports and 50% ERQ retention caps).
- **FEPD-1 Circular No. 45 (December 02, 2026):** Monitoring of Receipt of Income from Foreign Sources (customer profiling, counterparty transparency, and expected volume consistency).
- **FEPD-1 Circular No. 03 (January 08, 2026):** Streamlining Disposal of Inward Remittances, SWIFT UETR traceability, and electronic reporting (discontinuation of paper Form-C / Form-C (ICT)).
- **FEPD-1 Circular No. 44 (December 01, 2026):** Export Subsidy / Cash Incentive guidelines for Software, ITES, and Hardware exports.
- **GFET (Chapter 13 & Chapter 19):** Exporters' Retention Quota (ERQ) permitted uses and International Corporate Card rules.

---

## Repository Structure

```text
brac-bank-cross-border-remittance-blueprint/
├── README.md
├── LICENSE
├── .gitignore
├── docs/
│   ├── 01-execution-blueprint.md
│   ├── 02-it-services-vs-physical-goods.md
│   └── 03-erq-permitted-expenses-guide.md
├── templates/
│   ├── brac-bank-pre-clearance-memo-general.md
│   ├── brac-bank-pre-clearance-memo-saas-google-microsoft.md
│   └── ubo-and-counterparty-declaration-template.md
├── compliance/
│   ├── inflow-compliance-checklist.json
│   ├── inflow-compliance-checklist.md
│   ├── aml-cft-interview-qa-prep.md
│   └── counterparty-jurisdiction-matrix.csv
└── treasury/
    ├── monthly-scale-tiers-and-erq-model.csv
    └── erq_calculator.py
```

---

## Quick Start

1. **Customize Your Pre-Clearance Memo:** Open `templates/brac-bank-pre-clearance-memo-saas-google-microsoft.md` (or the general version) and populate your RJSC, Trade License, e-TIN, VAT BIN, and Ultimate Beneficial Ownership (UBO) details.
2. **Map Your ~30-Country Counterparties:** Update `compliance/counterparty-jurisdiction-matrix.csv` with your exact contracting hubs (e.g., Google Asia Pacific Pte. Ltd., Google Ireland Ltd., Microsoft Regional Sales Pte. Ltd., Microsoft Corporation).
3. **Run Treasury & ERQ Projections:** Execute `python treasury/erq_calculator.py` to model BDT encashment vs. 50% USD ERQ retention across Phase 1 (BDT 10 Cr), Phase 2 (BDT 50 Cr), and Phase 3 (BDT 100 Cr) tiers.
4. **Prepare for AML/CFT Onboarding Review:** Review `compliance/aml-cft-interview-qa-prep.md` with your finance, technical, and tax leads before meeting BRAC Bank's Corporate & AD Compliance team.

---

> **Disclaimer:** This repository provides operational and structural preparation materials based on publicly available Bangladesh Bank circulars and standard AD banking practices. Always verify live circular applicability, tax/VAT obligations, and account terms directly with BRAC Bank PLC. and a qualified Bangladeshi Chartered Accountant / corporate forex counsel.
