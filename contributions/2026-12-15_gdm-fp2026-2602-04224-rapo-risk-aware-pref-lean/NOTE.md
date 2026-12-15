# formal-papers-2026: RAPO Risk-Aware Preference Optimization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wei-Zhang-Hu), [github:google-deepmind/formal-papers-2026/2602.04224](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04224)
- **Date (UTC):** 2026-12-15T16:52:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2189d8468c6c1bc2`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_rapo_risk_aware_pref.py`](src/verify_gdm_rapo_risk_aware_pref.py), [`lean/GdmRapoRiskAwarePref.lean`](lean/GdmRapoRiskAwarePref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04224](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04224)) formalizes Wei, Zhang, and Hu's RAPO risk-aware preference optimization for safe reasoning in Lean 4.

## Our Verified Contribution

1. **Universal Risk-Calibrated Preference Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q RAPO Risk-Aware Preference Audit (Python `0/0/0`, `2189d8468c6c1bc2`):** exact rational/integer audit.
