# formal-papers-2026: Linear Model Extraction via Factual and Counterfactual Queries (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Otto-Kurtz-denHertog-Birbil), [github:google-deepmind/formal-papers-2026/2602.09748](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09748)
- **Date (UTC):** 2026-12-17T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df46297b7e93ac29`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_linear_model_extraction.py`](src/verify_gdm_linear_model_extraction.py), [`lean/GdmLinearModelExtraction.lean`](lean/GdmLinearModelExtraction.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09748](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09748)) formalizes Otto, Kurtz, den Hertog, and Birbil's linear model extraction via factual and counterfactual queries in Lean 4.

## Our Verified Contribution

1. **Universal Counterfactual-Query Recovery Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Linear Model Extraction Audit (Python `0/0/0`, `df46297b7e93ac29`):** exact rational/integer audit.
