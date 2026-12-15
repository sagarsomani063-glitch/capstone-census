# Guided Run (With Agent Specification and Grounding Pack)

**Assistant used:** Free Claude (browser)

## User Message
[Full contents of `agent/agent_spec.md` and `agent/grounding_pack.md`, followed by:]

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Verbatim Assistant Reply
Tier-2 launch shortlist
The top 10 of the 107 Tier-2 districts, scored with the base weights (40% population growth, 30% literacy, 30% internet adoption):
RankIDDistrictStateScoreStatus11225JainagarWest Bengal1.9207Stable21130JaigarhTamil Nadu1.5845Stable31150SurnagarKerala1.5521Stable41146ShivgarhKerala1.3984Stable51123DevoraTamil Nadu1.2279Stable61148DevganjKerala1.1946Stable71210BhaurOdisha1.0724Borderline81125LakpallyTamil Nadu1.0523Borderline91142LaknagarKerala0.9229Borderline101167RamwadaPunjab0.8868BorderlineWhich are safe under different weightings
Wave-1 core (6 districts): 1225, 1130, 1150, 1146, 1123 and 1148 stayed in the top 10 under all four weightings tested. Those were the base weights plus a growth-heavy (0.60 / 0.20 / 0.20), a literacy-heavy (0.20 / 0.50 / 0.30) and a digital-heavy (0.25 / 0.25 / 0.50) version.
Wave-2 conditional (4 districts): 1210, 1125, 1142 and 1167 dropped out under at least one weighting. Treat them as options pending local commercial validation. The digital-heavy weighting changed the list the most, with 7 of the 10 districts overlapping the base list. The growth and literacy weightings each kept 9.
Caveats
- "Safe" means stable across the four weightings tested, not guaranteed demand. The scores show how a district ranks against the 107-district average, not market size or expected sales.
- The cut-off is thin. Rank 10 scores 0.8868 and rank 11 scores 0.7915, a gap of only 0.0953. Rank 10 is not clearly better than rank 11, so check local operational fit before treating it as one.
- The list is geographically spread. It covers 5 states: Kerala (4), Tamil Nadu (3), and West Bengal, Odisha and Punjab (1 each). This matters for distribution and marketing logistics.
- Income is a guardrail, not part of the score. Internet adoption and per-capita income are strongly correlated (0.8077), so income was left out of the score to avoid double-counting. The Tier-2 average is INR 85,338.17. The committed outputs don't show each shortlisted district's income, so I can't confirm any of them against that guardrail.
- Correlation isn't causation. Why internet adoption and income move together is cause unknown.
- The weights are a leadership judgement, not a finding. Different priorities would change the borderline ranks.
- There are data-quality limits. 14 blank internet values were filled with the average (27.953%), and 3 impossible literacy values (above 100) were replaced with the median (75.4%). The census data is also synthetic and covers a single interval.
Final launch approval should stay with your leadership team and analysts, who can validate the Wave-1 districts locally before committing budget.