# formal-papers-2026: Cost-Benefit Analysis for PMU Placement in Power Grids (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bjorkman-English-Koch), [github:google-deepmind/formal-papers-2026/2601.19775](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19775)
- **Date (UTC):** 2026-12-14T05:49:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da2db1bc2926894f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_pmu_placement_powergrid.py`](src/verify_gdm_pmu_placement_powergrid.py), [`lean/GdmPmuPlacementPowergrid.lean`](lean/GdmPmuPlacementPowergrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.19775](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19775)) formalizes Bjorkman, English, and Koch's PMU placement power-domination cost-benefit analysis in Lean 4.

## Our Verified Contribution

1. **Universal Power-Domination Monitoring Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q PMU Placement Power-Grid Audit (Python `0/0/0`, `da2db1bc2926894f`):** exact rational/integer audit.
