# Part C Findings — Launch Shortlist and Caveats

**(a) The Top-10 Tier-2 Launch Shortlist**
Under the base weighting (`0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`), the ten highest-scoring Tier-2 districts from `outputs/part_c_top10.csv` are:

1. `1225` — Jainagar, West Bengal (`1.9207`)
2. `1130` — Jaigarh, Tamil Nadu (`1.5845`)
3. `1150` — Surnagar, Kerala (`1.5521`)
4. `1146` — Shivgarh, Kerala (`1.3984`)
5. `1123` — Devora, Tamil Nadu (`1.2279`)
6. `1148` — Devganj, Kerala (`1.1946`)
7. `1210` — Bhaur, Odisha (`1.0724`)
8. `1125` — Lakpally, Tamil Nadu (`1.0523`)
9. `1142` — Laknagar, Kerala (`0.9229`)
10. `1167` — Ramwada, Punjab (`0.8868`)

**(b) Stable vs. Borderline Districts and How to Use Each Group**
Six of the ten districts (`stable_in_all_four_count = 6`) remain in the top ten under the base weights and all three alternative weight sets (`growth`, `literacy`, `digital`): `1123` (Devora, Tamil Nadu), `1130` (Jaigarh, Tamil Nadu), `1146` (Shivgarh, Kerala), `1148` (Devganj, Kerala), `1150` (Surnagar, Kerala), and `1225` (Jainagar, West Bengal). The remaining four districts—`1210` (Bhaur, Odisha), `1125` (Lakpally, Tamil Nadu), `1142` (Laknagar, Kerala), and `1167` (Ramwada, Punjab)—are borderline because they drop out under at least one alternative weighting (overlap is `9` under `growth`, `9` under `literacy`, and `7` under `digital`). Leadership should treat the six stable districts as the **core Wave-1 launch commitments**, while treating the four borderline districts as **Wave-2 or conditional candidates** that require local commercial, distribution, and income-guardrail checks before committing capital.

**(c) The Tenth-vs.-Eleventh Cut-Off Gap**
The gap between the tenth district (`1167`, `rank_10_score = 0.8868`) and the eleventh district (`rank_11_score = 0.7915`) is `0.0953` (`0.8868 - 0.7915`), which is modest relative to the spread within the top ten (`1.9207 - 0.8868 = 1.0339`), showing that the ten-district cut-off is a practical planning boundary rather than a sharp natural break.

**(d) Geographic Spread and Business Risk**
The shortlist spans `5` distinct states (`top10_states_distinct = 5`: Kerala with 4 districts, Tamil Nadu with 3, and West Bengal, Odisha, and Punjab with 1 each), which increases distribution complexity, regional warehouse costs, and state-level regulatory and marketing localisation effort compared with a tighter regional cluster.

**(e) Key Caveats**
- **Weights are a judgement, not a finding:** The `0.40 / 0.30 / 0.30` base weights reflect leadership's strategic priorities rather than a statistical discovery, so changing those priorities changes the borderline ranks.
- **Correlation is not causation:** Even where indicators move together—such as internet adoption and per-capita income (`0.8077`) or literacy and internet adoption (`0.4018`)—the data cannot prove that improving one indicator causes another or directly drives brand sales.
- **Data limitations:** All figures are synthetic district-level averages over a single 2011–2021 census interval (with `14` internet values imputed using `mean_internet_observed = 27.9530`), so real-world launch decisions must be validated with actual local retail, competition, and demand data.