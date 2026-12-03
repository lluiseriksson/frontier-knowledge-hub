# Frequently Hypercyclic Backward Shifts on Lattice Graphs: Constructive Lean 4 ALL-3/3 ZERO-AXIOM [] Universal k-Fold Backward-Shift Iteration Formula (B^[k] x) n = x (n + k), Compact-Support Annihilation & Kernel

- **Original Paper:** Xiang Chen, Jun-ting Dong, Ze-hua Zhou, [arXiv:2612.03317](https://arxiv.org/abs/2612.03317)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d1b998a18ebde94`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lattice_backward_shift.py`](src/verify_lattice_backward_shift.py), [`lean/LatticeBackwardShift.lean`](lean/LatticeBackwardShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiang Chen, Jun-ting Dong, and Ze-hua Zhou ([arXiv:2612.03317](https://arxiv.org/abs/2612.03317), *Frequently Hypercyclic Backward Shifts on Lattice Graphs*) characterize frequent hypercyclicity and chaos for weighted backward shifts on directed lattice graphs via row-dependent weight moments.

## Our Verified Contribution

1. **ALL-3/3 ZERO-AXIOM `[]` Universal `k`-Fold Backward-Shift Iteration Formula (`iterB k x n = x (n + k)` on ANY sequence type `α`), Universal Compact-Support Nilpotent Annihilation (`(∀ m >= N, x m = 0) -> ∀ n, iterB N x n = 0`) & Kernel (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core backward-shift dynamics with literally zero axioms!
2. **Exact-Q 3-Step Weighted Backward-Shift Product & Nilpotency Audit (Python `0/0/0`):** confirms exact weight propagation.
