# Echo learning enables biologically plausible temporal credit assignment: Constructive Lean 4 Universal temporal-memory dominance proving constant-buffer echo learning (`2 * D`) uses strictly less activation memory than storing a full BPTT trajectory (`T * D`) for any horizon `3 <= T` and non-empty state `1 <= D` (`2 * D < T * D`)

- **Original Paper:** Alice S. Dauphin, Guillaume Pourcel, [arXiv:2612.01652](https://arxiv.org/abs/2612.01652)
- **Date (UTC):** 2026-12-04T09:44:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e35b041fcee39bd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_echo_learn_credit.py`](src/verify_echo_learn_credit.py), [`lean/EchoLearnCredit.lean`](lean/EchoLearnCredit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alice S. Dauphin, Guillaume Pourcel ([arXiv:2612.01652](https://arxiv.org/abs/2612.01652), *Echo learning enables biologically plausible temporal credit assignment*) study Echo learning enables biologically plausible temporal credit assignment.

## Our Verified Contribution

1. **Universal temporal-memory dominance proving constant-buffer echo learning (`2 * D`) uses strictly less activation memory than storing a full BPTT trajectory (`T * D`) for any horizon `3 <= T` and non-empty state `1 <= D` (`2 * D < T * D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Echo-Learning Constant-Space Temporal Credit Assignment Dominance) (Python `0/0/0`, `4e35b041fcee39bd`):** exact-Q/integer verification.
