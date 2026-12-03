# Phase Transition in a Long-Range Ising Model with Competing Interactions: Constructive Lean 4 Universal Long-Range Ferromagnetic Tail Crossover (r >= lam+1 -> r^d > lam) & Exponent Hierarchy

- **Original Paper:** Eric O. Endo, Hans Wang, Lai Zhang, Lenan Zhang, [arXiv:2612.03294](https://arxiv.org/abs/2612.03294)
- **Date (UTC):** 2026-12-03T17:02:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81d40c2103bd2b3a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_competing_ising_lr.py`](src/verify_competing_ising_lr.py), [`lean/CompetingIsingLr.lean`](lean/CompetingIsingLr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eric O. Endo, Hans Wang, Lai Zhang, Lenan Zhang ([arXiv:2612.03294](https://arxiv.org/abs/2612.03294), *Phase Transition in a Long-Range Ising Model with Competing Interactions*) prove a low-temperature phase transition for long-range competing Ising couplings 1/r^alpha - lam/r^{alpha'} with threshold lam_F > 1.

## Our Verified Contribution

1. **Universal Long-Range Ferromagnetic Tail Crossover (r >= lam+1 -> r^d > lam) & Exponent Hierarchy (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Competing Coupling Sign-Crossover Audit (Python `0/0/0`, `81d40c2103bd2b3a`):** exact-Q/integer verification.
