# India Tier-2 Opportunity Map — Decision Pack

This repository builds a reproducible, transparent shortlist of the top ten Tier-2 Indian districts for a consumer-brand launch, progressing from raw data cleaning (Part A) and state/correlation diagnostics (Part B) to weighted scoring and sensitivity testing (Part C) and governed AI-assisted reporting (Part D).

## Run Order (From Repository Root)

Run the scripts in this exact order from the repository root:

```bash
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py

demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529

Pinned Cleaning Rules & Rationale (Part A)
Values computed before replacing or filling anything: median_valid_literacy (75.4000) was computed on the de-duplicated demographic table before replacing impossible values, and mean_internet_observed (27.9530) and mean_smartphone_observed (25.1102) were computed across the entire raw digital-economy table before filling blanks or joining.

Drop exact duplicates (keep="first"): Exact duplicate demographic rows (12) are dropped so no district is counted twice in defect counts or state averages.

Count defects before replacement: Defect counts are recorded right after deduplication and before any cleaning so the audit log reflects the true raw data quality.

Standardise state names: Stripping spaces, lower-casing, and mapping abbreviations (m.p., u.p., tamilnadu, w. bengal) prevents the same state from splitting into 19 fragmented groups instead of 12.

Replace impossible literacy (> 100): Values above 100 (3 rows) are impossible percentages and are replaced with the pre-computed median_valid_literacy (75.4000) so outliers do not distort z-scores.

Fill blank digital indicators: Missing internet_users_pct (14) and smartphone_users_pct (11) cells are filled with their pre-computed observed means (27.9530 and 25.1102) rather than dropping entire districts from the dataset.

Inner join on district_id: Only districts present in both tables (236 rows) can be scored on both demographic and digital criteria, leaving 10 economy-only rows excluded.

Drop population_2021 == 0: Two joined districts with 0 recorded 2021 population are dropped because a 10-year population growth rate cannot be computed for them.

Compute growth_pct: Ten-year percentage growth (population_2021 - population_2011) / population_2011 * 100 puts districts of different population sizes on a comparable expansion scale.

Filter to Tier-2: Filtering to city_tier == "Tier-2" isolates the 107 target districts leadership asked to evaluate.

Repository Structure
generate_data.py, helpers.py: Provided scripts committed verbatim.

code/: part_a.py, part_b.py, part_c.py.

outputs/: fingerprint.txt, part_a_results.txt, part_b_results.txt, part_b_state_table.csv, part_b_correlation.csv, part_c_results.txt, part_c_top10.csv.

docs/: kpi_tree.md, data_dictionary.md, part_b_findings.md, part_c_findings.md, chart_spec.md, executive_memo.md.

agent/: agent_spec.md, grounding_pack.md, baseline_run.md, run_1.md, verification_log.md.

AI Assistance Disclosure
I began by briefing an AI assistant on the official project requirements, role, and analytical decision rules, and used it to help draft, review, and structure the Python scripts (code/part_a.py, code/part_b.py, code/part_c.py) and Markdown documentation templates. I executed all scripts locally from the repository root, verified every generated number against the outputs/ files, and ran and manually audited the Part D browser assistant tests in agent/verification_log.md.