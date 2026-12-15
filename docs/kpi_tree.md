## KPI Tree — India Tier-2 Launch Shortlist

- **North Star: Launch Attractiveness of the Shortlist**
  - **Formula / Source:** Mean weighted score across the 10 shortlisted districts in `outputs/part_c_top10.csv`
  - **Current Value:** `1.2813`
  - **Owning Team:** Market Expansion Strategy Lead

  - **Influencing Metrics (Shortlist Drivers)**
    1. **Shortlist Mean Standardised Population Growth (`z_growth`)**
       - **Formula / Source:** Mean of `z_growth` across the 10 rows of `outputs/part_c_top10.csv`, where `z_growth = (growth_pct - mean) / std` over the 107 Tier-2 districts (`tier2_mean_growth_pct = 11.3003`)
       - **Current Value:** `1.5227`
       - **Owning Team:** Demographics & Market Sizing Team
       - **How it moves the North Star:** With a `0.40` weight, every `1.0000` unit increase in shortlist mean `z_growth` raises the North Star by `0.4000` points.
    2. **Shortlist Mean Standardised Literacy (`z_literacy`)**
       - **Formula / Source:** Mean of `z_literacy` across the 10 rows of `outputs/part_c_top10.csv`, where `z_literacy = (literacy_pct - mean) / std` over the 107 Tier-2 districts (`tier2_mean_literacy_pct = 75.5271`)
       - **Current Value:** `1.2624`
       - **Owning Team:** Consumer Insights Team
       - **How it moves the North Star:** With a `0.30` weight, every `1.0000` unit increase in shortlist mean `z_literacy` raises the North Star by `0.3000` points.
    3. **Shortlist Mean Standardised Internet Adoption (`z_internet`)**
       - **Formula / Source:** Mean of `z_internet` across the 10 rows of `outputs/part_c_top10.csv`, where `z_internet = (internet_users_pct - mean) / std` over the 107 Tier-2 districts (`tier2_mean_internet_pct = 27.3951`)
       - **Current Value:** `0.9782`
       - **Owning Team:** Digital Growth Team
       - **How it moves the North Star:** With a `0.30` weight, every `1.0000` unit increase in shortlist mean `z_internet` raises the North Star by `0.3000` points.
    - **Weighted Sum Verification:** `0.40 * 1.5227 + 0.30 * 1.2624 + 0.30 * 0.9782 = 1.2812` (reproduces the North Star `1.2813` within 4-decimal rounding).
    - **Why Raising Tier-2 Pool Means Does Not Raise the North Star:** Z-scores are centred on the Tier-2 pool means (`tier2_mean_growth_pct`, `tier2_mean_literacy_pct`, `tier2_mean_internet_pct`), so the pool means set the zero point and only a district's position relative to them moves its score.

  - **Guardrail Metrics (Must Not Be Harmed)**
    1. **Tier-2 Mean Per-Capita Income (`tier2_mean_income_inr`)**
       - **Formula / Source:** `tier2_mean_income_inr` from `outputs/part_a_results.txt`
       - **Current Value:** `INR 85338.1682`
       - **Owning Team:** Commercial & Pricing Team
       - **Risk if North Star is pushed blindly:** Pushing the weighted score without checking income could concentrate launches in fast-growing districts with weak purchasing power, hurting unit economics.
    2. **Share of Imputed Internet Values**
       - **Formula / Source:** `blank_internet / economy_rows` from `outputs/part_a_results.txt` (`14 / 246`)
       - **Current Value:** `0.0569` (`5.6911%`)
       - **Owning Team:** Data Engineering Team
       - **Risk if North Star is pushed blindly:** Selecting districts whose `internet_users_pct` was imputed rather than directly observed could push the brand into markets based on an average placeholder rather than real digital demand.
    3. **Districts Lost to Unmatched Join and Zero-Population Rule**
       - **Formula / Source:** `economy_only_rows` (`10`) and `inner_merge_rows - rows_after_dropping_zero_population` (`236 - 234 = 2`) from `outputs/part_a_results.txt`
       - **Current Value:** `10` unmatched economy-only districts and `2` zero-population districts (`12` districts excluded in total)
       - **Owning Team:** Data Governance & Operations Team
       - **Risk if North Star is pushed blindly:** Ignoring dropped districts could cause the brand to overlook viable Tier-2 markets that were only excluded due to missing census or join records.

- **Analytical Framing:** This KPI tree is **descriptive** because it summarises the historical and current cleaned district metrics that make up the score, while Part C adds a **prescriptive** ranking and sensitivity check to recommend which ten districts to shortlist.