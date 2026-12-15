# Executive Memo — India Tier-2 Launch Shortlist

**To:** Executive Leadership Team  
**From:** Strategy & Analytics Team  
**Subject:** Recommended Tier-2 Launch Shortlist and Phased Rollout  

**Problem:** Next year's market expansion requires selecting ten Tier-2 districts from 107 cleaned candidates (`districts_Tier_2 = 107`) that balance population growth, literacy, and digital adoption. Picking cities without a transparent, reproducible ranking risks committing launch budgets to markets with weak fundamentals or hidden data errors.

**Challenge:** Two technical issues complicate the selection. First, the raw tables contained 12 duplicate rows, 19 inconsistent state spellings, 3 impossible literacy entries above 100%, 2 zero-population records, and 14 blank internet values imputed with the observed mean (`27.9530%`). Second, internet adoption and per-capita income are strongly correlated (`0.8077`, above the `0.70` multicollinearity limit); why they move together is cause unknown, so weighting both would double-count the same signal. Per-capita income (`INR 85338.1682` Tier-2 mean) is therefore excluded from the score and retained as a guardrail.

**Resolution:** Using the base weights (`40%` growth, `30%` literacy, `30%` internet), I recommend a **two-wave launch** led by `1225` (Jainagar, West Bengal, `1.9207`), `1130` (Jaigarh, Tamil Nadu, `1.5845`), and `1150` (Surnagar, Kerala, `1.5521`). Commit Wave-1 budgets to the **6 stable districts** (`1123`, `1130`, `1146`, `1148`, `1150`, `1225`) that remain in the top ten across all four weighting tests, and hold the **4 borderline districts** (`1210`, `1125`, `1142`, `1167`) for Wave-2 validation—especially given the narrow `0.0953` gap between Rank 10 (`0.8868`) and Rank 11 (`0.7915`).

**Caveat & Next Step:** Because the shortlist spans 5 states and relies on synthetic single-interval averages rather than local demand data, shifting strategic weights or retail realities could change borderline ranks. **Next step:** Regional Expansion Lead to complete local distributor and income-guardrail audits for the 6 Wave-1 districts by **15 January 2027**.