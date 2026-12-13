# formal-papers-2026: Minimal Weight Perturbations & Low-Rank Backdoors (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Evans-Tanner), [github:google-deepmind/formal-papers-2026/2601.16880](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16880)
- **Date (UTC):** 2026-12-13T16:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e2335a914026525`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_min_weight_backdoor.py`](src/verify_gdm_min_weight_backdoor.py), [`lean/GdmMinWeightBackdoor.lean`](lean/GdmMinWeightBackdoor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16880](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16880)) formalizes Evans and Tanner's minimal weight perturbations for low-rank activated backdoor attacks in Lean 4.

## Our Verified Contribution

1. **Universal Low-Rank Weight-Perturbation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Minimal Weight Perturbation Audit (Python `0/0/0`, `6e2335a914026525`):** exact rational/integer audit.
