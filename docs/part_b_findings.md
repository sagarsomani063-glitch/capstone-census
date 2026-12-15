# Part B Findings — State View and Indicator Overlap

**(a) State Leaders and Whether One State Dominates**
Across the `12` states in the Tier-2 pool (`state_count_tier2 = 12`), Tamil Nadu leads in both population growth (`15.7766%`) and literacy (`81.8444%`), while Kerala leads in internet adoption (`46.9667%`, ahead of Tamil Nadu at `33.1392%`). Because leadership is split between Tamil Nadu on demographic expansion and literacy and Kerala on digital reach—and other states such as Odisha (`13.3074%` growth) and West Bengal (`12.2599%` growth) also rank high on individual criteria—no single state dominates across all launch dimensions.

**(b) Multicollinearity Check and Weighting Decision**
Only `1` pair of indicators exceeds the `0.70` absolute correlation threshold (`pairs_above_0_70_count = 1`): `internet_users_pct` and `per_capita_income_inr`, which have a correlation of `0.8077` (`corr_internet_income = 0.8077`). As a result, `per_capita_income_inr` receives **no weight** in the launch score (it is retained only as a guardrail), while `internet_users_pct` is kept as one of the three core criteria leadership requested. If both indicators were weighted in the score, they would double-count the same underlying economic-digital signal and silently give combined affluence-and-connectivity far more influence than intended.

**(c) Independent Indicators as Separate Criteria**
Population growth is nearly independent of both internet adoption (`corr_growth_internet = -0.0237`) and literacy (`corr_growth_literacy = 0.1664`), and literacy and internet adoption show only a moderate correlation (`corr_literacy_internet = 0.4018`). Because these three surviving indicators move largely separately rather than in lockstep, each adds distinct information to the composite score—capturing market expansion, consumer readiness, and digital reach without redundancy.

**(d) Lurking Variable (Correlation vs. Causation)**
A lurking variable such as historical state-level investment in urban infrastructure and education—or higher household income (`corr_literacy_income = 0.3111`, `corr_internet_income = 0.8077`)—could explain why a high-literacy district also shows high internet use without literacy itself causing internet adoption.

**(e) Limitation of District Averages**
A district-level average (such as mean per-capita income or internet adoption) can be skewed by a small affluent urban pocket or high-earning outliers, hiding wide within-district inequality and misrepresenting the actual mass-market shoppers a consumer brand would reach.
