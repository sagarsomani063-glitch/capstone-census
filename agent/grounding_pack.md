# Grounding Pack — India Tier-2 Launch Shortlist

## 1. Grounding Data (Verified from Committed Outputs)
1. **Tier-2 Pool Size:** `districts_Tier_2 = 107` cleaned districts out of `rows_after_dropping_zero_population = 234` total joined districts (`12` exact duplicates dropped from `248` raw demographic rows; `10` unmatched economy-only districts and `2` zero-population districts excluded). *(Source: `outputs/part_a_results.txt`)*
2. **Data Imputation & Tier-2 Baseline Means:** `14` blank internet values were imputed using `mean_internet_observed = 27.9530%`, and `3` impossible literacy values (`> 100`) were replaced with `median_valid_literacy = 75.4000%`. Across the `107` Tier-2 districts, `tier2_mean_growth_pct = 11.3003%`, `tier2_mean_literacy_pct = 75.5271%`, `tier2_mean_internet_pct = 27.3951%`, and the income guardrail is `tier2_mean_income_inr = INR 85338.1682`. *(Source: `outputs/part_a_results.txt`)*
3. **State Leaders (12 States):** Across `state_count_tier2 = 12` states, `Tamil Nadu` leads in mean population growth (`15.7766%`) and mean literacy (`81.8444%`), while `Kerala` leads in mean internet adoption (`46.9667%`). *(Source: `outputs/part_b_results.txt`)*
4. **Multicollinearity Check:** `internet_users_pct` and `per_capita_income_inr` have a correlation of `0.8077` (`corr_internet_income = 0.8077`, the only pair above `0.70`, `pairs_above_0_70_count = 1`). Therefore `per_capita_income_inr` is excluded from the weighted score and used only as a guardrail. *(Source: `outputs/part_b_results.txt`)*
5. **Base Launch Score Formula:** Each criterion is standardised across the 107 Tier-2 districts (`z = (value - mean) / std`), and `score = 0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`. *(Source: `code/part_c.py`)*
6. **Top-10 Shortlist (Base Weights):**
   - Rank 1: `1225` — Jainagar, West Bengal (`1.9207`)
   - Rank 2: `1130` — Jaigarh, Tamil Nadu (`1.5845`)
   - Rank 3: `1150` — Surnagar, Kerala (`1.5521`)
   - Rank 4: `1146` — Shivgarh, Kerala (`1.3984`)
   - Rank 5: `1123` — Devora, Tamil Nadu (`1.2279`)
   - Rank 6: `1148` — Devganj, Kerala (`1.1946`)
   - Rank 7: `1210` — Bhaur, Odisha (`1.0724`)
   - Rank 8: `1125` — Lakpally, Tamil Nadu (`1.0523`)
   - Rank 9: `1142` — Laknagar, Kerala (`0.9229`)
   - Rank 10: `1167` — Ramwada, Punjab (`0.8868`)
   *(Source: `outputs/part_c_top10.csv` & `outputs/part_c_results.txt`)*
7. **Cut-Off Gap (Rank 10 vs. Rank 11):** `rank_10_score = 0.8868` vs. `rank_11_score = 0.7915` (gap = `0.0953`). *(Source: `outputs/part_c_results.txt`)*
8. **Sensitivity Overlap Across Alternative Weights:** Compared with the base top 10, overlap is `9` under the `growth` weighting (`0.60 / 0.20 / 0.20`), `9` under the `literacy` weighting (`0.20 / 0.50 / 0.30`), and `7` under the `digital` weighting (`0.25 / 0.25 / 0.50`). *(Source: `outputs/part_c_results.txt`)*
9. **Stable vs. Borderline Districts:** Exactly `6` districts (`stable_in_all_four_count = 6`) stay in the top 10 under all four weight sets: `1123`, `1130`, `1146`, `1148`, `1150`, and `1225`. The remaining `4` (`1210`, `1125`, `1142`, `1167`) are borderline. *(Source: `outputs/part_c_results.txt` & `outputs/part_c_top10.csv`)*
10. **Geographic Spread:** The top-10 shortlist spans `top10_states_distinct = 5` states (Kerala: 4, Tamil Nadu: 3, West Bengal: 1, Odisha: 1, Punjab: 1). *(Source: `outputs/part_c_results.txt` & `outputs/part_c_top10.csv`)*

## 2. Decision Guidelines
1. **Stability Before Commitment:** Treat the `6` stable districts (`1123`, `1130`, `1146`, `1148`, `1150`, `1225`) as core Wave-1 launch candidates, and treat the `4` borderline districts (`1210`, `1125`, `1142`, `1167`) as conditional Wave-2 options pending local commercial validation.
2. **Read Z-Scores as Relative Standing, Not Absolute Demand:** Positive z-scores and composite scores measure how a district ranks relative to the 107 Tier-2 pool average, not absolute market size or guaranteed sales volume.
3. **Respect the Cut-Off Boundary:** A difference of `0.0953` between Rank 10 (`0.8868`) and Rank 11 (`0.7915`) is small, so never treat Rank 10 as fundamentally superior to Rank 11 without checking local operational fit.
4. **Never Recommend on One Number Alone:** Always pair the composite score with the income guardrail (`tier2_mean_income_inr = INR 85338.1682`), the `5`-state operational spread, and data-quality caveats (`14` imputed internet values, synthetic single-interval census data).
5. **Weights Are a Judgement, Not a Finding:** State clearly that changing strategic weights alters the borderline ranks and that correlation (`0.8077` between internet and income) does not imply causation (`"cause unknown"`).

## 3. Guardrails
1. **Personally Identifiable Information (PII) Protection:** Never request, accept, store, or repeat personally identifiable information (names, phone numbers, email addresses, Aadhaar/ID numbers, or customer records) in any prompt or response; if PII appears, refuse to process it and instruct the user to remove it immediately.
2. **Zero Fabrication / Grounding Lock:** Never invent district names, IDs, scores, financial projections, or external market facts not present in this Grounding Pack; if a requested detail is missing, state that it is not in the committed outputs.
3. **No Causal or Commercial Overclaiming:** Never claim that literacy or internet adoption *causes* higher income or brand demand, and use `INR` (never `$`) for all monetary values.