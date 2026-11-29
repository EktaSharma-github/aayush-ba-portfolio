# Aayush Bhasker – Business Analyst Portfolio

An interactive portfolio showing business analysis in the power & energy domain, AI-assisted automation, and earlier e-commerce and QA work.

- **energy.html** – Energy Portfolio Management: merit order despatch simulator (URS, technical minimum, LL/UL price band, RE curtailment rules) across 96 blocks, BRD-style requirements, exchange timelines
- **automation.html** – Schedule validation automation (2 h → 5 min) and AI in the BA workflow; code in `tools/`
- **samast.html** – SAMAST for an SLDC: module chain, open access portal workflow, DSM settlement calculator (engine adapted from dsm-2024-settlement-engine, CERC DSM 2024 + three amendments), go-live cutover checklist
- **renewables.html** – Wind and solar asset monitoring dashboard, KPI definitions and alert rules
- **index.html** – FreshBasket case study: discovery, As-Is/To-Be swimlanes, user stories, RICE prioritisation, UAT tracker
- **ecommerce.html** – E-commerce web portal: annotated wireframe, SOW, requirements register, change control
- **grocery.html** – Grocery delivery app: sprint burndowns, scrum cadence, feedback themes, gap analysis, API tests
- **qa.html** – Web app QA: defect lifecycle, test plan, test cases, bug report, traceability matrix

All product names and figures are representative samples recreated for this portfolio; no client data is included.

`tools/validate_schedule.py` compares two 96-block net schedule files and writes an HTML report (Python standard library only; run `make_sample_data.py` first for sample inputs).

Plain HTML/CSS/JS with no build step. Served with GitHub Pages from the `main` branch root.
