# formal-papers-2026: Annuity Payment Model Ruin IDE (Constructive Lean 4.36.0 Balance Split)

- **Original Source:** Google DeepMind (formalizing Platon Promyslov), [github:google-deepmind/formal-papers-2026/2601.01447](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01447)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4eeee640e0aaaba`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_annuity_ruin_ide.py`](src/verify_gdm_annuity_ruin_ide.py), [`lean/GdmAnnuityRuinIde.lean`](lean/GdmAnnuityRuinIde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01447](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01447)) formalizes Platon Promyslov's integro-differential ruin equation for annuity payment models in Lean 4.

## Our Verified Contribution

1. **Universal Actuarial Ruin-Survival Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Annuity Ruin-Survival Audit (Python `0/0/0`, `e4eeee640e0aaaba`):** exact-Q/integer verification.
