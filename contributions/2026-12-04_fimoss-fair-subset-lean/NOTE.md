# FIMOSS: Fair In-Context Learning via Multi-Objective Subset Selection: Constructive Lean 4 Universal fair-shot quota identity proving assigning `k` in-context exemplars to each of `G` demographic groups (`1 <= G`) leaves zero inter-group remainder (`(G * k) % G = 0` and `(G * k) / G = k`)

- **Original Paper:** Manish Chandra, Debasis Ganguly, Iadh Ounis, [arXiv:2612.01685](https://arxiv.org/abs/2612.01685)
- **Date (UTC):** 2026-12-04T09:44:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf67e48ce8dc2e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fimoss_fair_subset.py`](src/verify_fimoss_fair_subset.py), [`lean/FimossFairSubset.lean`](lean/FimossFairSubset.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manish Chandra, Debasis Ganguly, Iadh Ounis ([arXiv:2612.01685](https://arxiv.org/abs/2612.01685), *FIMOSS: Fair In-Context Learning via Multi-Objective Subset Selection*) study FIMOSS: Fair In-Context Learning via Multi-Objective Subset Selection.

## Our Verified Contribution

1. **Universal fair-shot quota identity proving assigning `k` in-context exemplars to each of `G` demographic groups (`1 <= G`) leaves zero inter-group remainder (`(G * k) % G = 0` and `(G * k) / G = k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FIMOSS Fair In-Context Learning Balanced-Quota Conservation) (Python `0/0/0`, `dcf67e48ce8dc2e9`):** exact-Q/integer verification.
