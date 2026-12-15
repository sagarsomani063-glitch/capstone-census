# Chart Specification — India Tier-2 Launch Decision

*(No chart images are committed; each specification below pairs the design rules with the exact committed data table.)*

---

## Chart 1: Top-10 Tier-2 Launch Shortlist by Composite Score
- **Question Answered:** Which ten Tier-2 districts score highest under the base weights, and which six remain stable across all four weightings?
- **Chart Type & Justifying Rule:** Horizontal bar chart — justified by the **comparison** rule, because it compares discrete district scores on a common scale and keeps district labels readable.
- **Axes & Units:** X-axis: Base Composite Launch Score (`score`, dimensionless weighted z-score); Y-axis: District (`district_id — district, state`, sorted descending).
- **Zero Baseline & Lie Factor:** Yes, the X-axis starts at `0.0000`. A non-zero baseline would shrink or exaggerate the visual bar lengths between Rank 1 (`1.9207`) and Rank 10 (`0.8868`), creating a lie factor above `1` and overstating small differences.
- **Colour Usage:** Categorical hue using a colour-blind-safe Okabe–Ito pair (no rainbow): Blue (`#0072B2`) for the `6` **Stable** districts (`1225`, `1130`, `1150`, `1146`, `1123`, `1148`) and Orange (`#E69F00`) for the `4` **Borderline** districts (`1210`, `1125`, `1142`, `1167`).

**Table of Values (from `outputs/part_c_top10.csv` & `outputs/part_c_results.txt`):**

| district_id | state | district | z_growth | z_literacy | z_internet | score | stability |
|---|---|---|---|---|---|---|---|
| 1225 | West Bengal | Jainagar | 2.3349 | 2.1200 | 1.1693 | 1.9207 | Stable |
| 1130 | Tamil Nadu | Jaigarh | 2.4970 | 1.3896 | 0.5629 | 1.5845 | Stable |
| 1150 | Kerala | Surnagar | 1.4684 | 1.1326 | 2.0833 | 1.5521 | Stable |
| 1146 | Kerala | Shivgarh | 0.2341 | 1.6331 | 2.7161 | 1.3984 | Stable |
| 1123 | Tamil Nadu | Devora | 1.4711 | 0.6456 | 1.4857 | 1.2279 | Stable |
| 1148 | Kerala | Devganj | 1.4948 | 1.2678 | 0.7211 | 1.1946 | Stable |
| 1210 | Odisha | Bhaur | 2.1119 | 1.6195 | -0.8608 | 1.0724 | Borderline |
| 1125 | Tamil Nadu | Lakpally | 1.7750 | 1.0920 | 0.0490 | 1.0523 | Borderline |
| 1142 | Kerala | Laknagar | 0.2970 | 0.4562 | 2.2239 | 0.9229 | Borderline |
| 1167 | Punjab | Ramwada | 1.5425 | 1.2678 | -0.3687 | 0.8868 | Borderline |

---

## Chart 2: State-Level Tier-2 Population Growth vs. Internet Adoption
- **Question Answered:** Does any single state dominate across growth, literacy, and internet adoption, or do states lead on different launch criteria?
- **Chart Type & Justifying Rule:** Scatter plot — justified by the **relationship** rule, because it tests the joint relationship between two continuous state-level averages while encoding a third continuous metric.
- **Axes & Units:** X-axis: Mean 10-Year Population Growth (`mean_growth_pct`, `%`); Y-axis: Mean Internet Adoption (`mean_internet_pct`, `%`).
- **Zero Baseline & Lie Factor:** No, axes are zoomed to the observed state ranges (`9%`–`17%` growth; `14%`–`50%` internet) rather than starting at zero. Because scatter plots encode values by point position rather than bar length from zero, zooming prevents dead whitespace without introducing a length-based lie factor.
- **Colour Usage:** Ordered magnitude encoded via saturation of a single colour-blind-safe Blue hue (`#0072B2`, light-to-dark saturation) representing `mean_literacy_pct` (`70.6889%` to `81.8444%`), with no rainbow palette.

**Table of Values (from `outputs/part_b_state_table.csv`):**

| state | districts | mean_growth_pct | mean_literacy_pct | mean_internet_pct |
|---|---|---|---|---|
| Tamil Nadu | 9 | 15.7766 | 81.8444 | 33.1392 |
| Odisha | 9 | 13.3074 | 76.6111 | 21.3281 |
| West Bengal | 9 | 12.2599 | 76.3333 | 29.6111 |
| Madhya Pradesh | 8 | 11.7846 | 73.1000 | 20.8625 |
| Rajasthan | 9 | 11.0295 | 70.6889 | 18.9556 |
| Kerala | 9 | 10.8830 | 81.6444 | 46.9667 |
| Punjab | 9 | 10.7597 | 73.3111 | 32.7562 |
| Gujarat | 9 | 10.4663 | 73.8333 | 30.2111 |
| Uttar Pradesh | 9 | 9.9677 | 76.0778 | 23.3111 |
| Karnataka | 9 | 9.9246 | 74.8778 | 26.2778 |
| Maharashtra | 9 | 9.7517 | 73.5667 | 29.1066 |
| Bihar | 9 | 9.7468 | 74.1667 | 15.4889 |

---

## Chart 3: Indicator Correlation Matrix (Multicollinearity Check)
- **Question Answered:** Which indicators overlap above the `0.70` multicollinearity threshold and must not both be weighted in the launch score?
- **Chart Type & Justifying Rule:** Annotated correlation heatmap — justified by the **relationship** rule, because it displays all pairwise linear relationships across the four candidate indicators in one compact matrix.
- **Axes & Units:** X-axis and Y-axis: The four Tier-2 indicators (`growth_pct`, `literacy_pct`, `internet_users_pct`, `per_capita_income_inr`), with Pearson correlation `r` (dimensionless, `-1.0000` to `+1.0000`) printed inside each cell.
- **Zero Baseline & Lie Factor:** Yes, the colour scale is anchored symmetrically at `0.0000` (`-1.0000` to `+1.0000`). Anchoring at zero ensures weak correlations near zero (such as `-0.0237`) appear neutral rather than visually exaggerated alongside `0.8077`.
- **Colour Usage:** Colour-blind-safe diverging palette from Orange (`#E69F00` for negative `r`) through White (`#FFFFFF` at `0.0000`) to Blue (`#0072B2` for positive `r`, saturation increasing with magnitude), with a bold border flagging `0.8077` (`internet_users_pct` & `per_capita_income_inr`).

**Table of Values (from `outputs/part_b_correlation.csv`):**

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

---

## Dashboard Layout
The three charts sit in a **tiled layout** (with Chart 1 on the left half as the primary ranked shortlist, Chart 2 on the top right for state-level context, and Chart 3 on the bottom right as the statistical methodology check). **Chart 2 (State Scatter Plot) acts as the primary interactive filter** for Chart 1, allowing leadership to click a state (such as Kerala or Tamil Nadu) to isolate its shortlisted districts; in addition, the reader gets a **Stability Status dropdown filter** (`All`, `Stable`, `Borderline`) to switch between all ten candidates and the six Wave-1 core districts.
