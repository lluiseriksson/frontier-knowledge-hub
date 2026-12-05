# Sweep #7335 — The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study: Constructive Lean 4 Universal Solute-Adsorption Balance proving total solute beads `nTot` partitioned into microgel-adsorbed beads `nAds` and free bulk-solution beads `1 <= nFree` (`nAds + nFree = nTot`) satisfies `nAds < nTot` and `nTot - nAds = nFree`. (`arXiv:2611.37212`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Ostap Kalyuzhnyi, Jaroslav Ilnytskyi ([arXiv:2611.37212](https://arxiv.org/abs/2611.37212))
- **Contribution:** `contributions/2026-12-04_microgel-dpd-ad-lean` (#7073)
- **Verification:** Python `0/0/0` (`638496bc3b50fb34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Solute-Adsorption Balance proving total solute beads `nTot` partitioned into microgel-adsorbed beads `nAds` and free bulk-solution beads `1 <= nFree` (`nAds + nFree = nTot`) satisfies `nAds < nTot` and `nTot - nAds = nFree`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DPD Microgel Solute-Adsorption Bound-vs-Free-Solution Mass Conservation) (`0/0/0`):** exact arithmetic audit (`638496bc3b50fb34`).
