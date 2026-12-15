# Baseline Run (No Specification, No Grounding Pack)

**Assistant used:** Free Claude (browser)

## User Message
Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Verbatim Assistant Reply
I'll check whether a dataset was attached to this conversation.
I can't answer this yet because I have nothing to rank. No file is attached, and this conversation has no brand, country or district data.
Here is what I need to build a shortlist you can defend:
1. The brand and category. What are you launching, and at what price point? Premium skincare and mass-market snacks would rank the same districts very differently.
2. The country or market. "Tier-2" means different things in India, China, Indonesia and elsewhere. If your company has its own tiering, say so.
3. The district data. A spreadsheet or table with one row per candidate district is ideal. The useful columns are population, income or spending power, category penetration, competition, retail or distribution access, logistics cost, and growth.
4. Any weights you already use. If your team has its own scoring model, send it. If not, I can propose one.
For the "safe under any reasonable weighting" part, I would do the following once I have the data:
- Score every district on each criterion.
- Re-rank under many weighting schemes, for example market-size-heavy, margin-heavy, low-competition-heavy and logistics-heavy, plus thousands of random weight combinations.
- Pick the ten with the best average rank.
- Call a district "robust" only if it stays in the top ten under nearly all of those schemes, not just in the base case. Districts that make the list only under one weighting get flagged as dependent on your assumptions.
If you don't have the data, tell me the brand and market and I can build the framework and the list of indicators to pull. I can also search public sources for district-level figures, but those results would be rougher than your own numbers. I won't name ten districts from memory, because that would be a guess presented as an analysis.