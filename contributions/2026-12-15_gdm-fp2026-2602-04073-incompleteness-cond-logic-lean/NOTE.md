# formal-papers-2026: Incompleteness in Quantified Conditional Logic (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kocurek-Walsh-Weiss), [github:google-deepmind/formal-papers-2026/2602.04073](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04073)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe18d6043d6ed4c7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_incompleteness_cond_logic.py`](src/verify_gdm_incompleteness_cond_logic.py), [`lean/GdmIncompletenessCondLogic.lean`](lean/GdmIncompletenessCondLogic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04073](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04073)) formalizes Kocurek, Walsh, and Weiss's incompleteness in quantified conditional logic in Lean 4.

## Our Verified Contribution

1. **Universal Modal-Conditional Semantics Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Quantified Conditional Logic Audit (Python `0/0/0`, `fe18d6043d6ed4c7`):** exact rational/integer audit.
