# How and Why to Train Your Control Barrier-Value Function: Constructive Lean 4 Universal Discrete-Time CBVF Forward Invariance proving if `0 <= h0`, decay factor `0 <= S - a`, positive scale `1 <= S`, and barrier inequality `(S - a) * h0 <= S * h1` holds in `Int`, then the next state stays safely inside the invariant set `0 <= h1`

- **Original Paper:** Manuel Hess, Matthew Kim, Dylan Hirsch, Azra Begzadic, Jorge Cortes, Soeren Hohmann, Sylvia Herbert, [arXiv:2612.06244](https://arxiv.org/abs/2612.06244)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50fdcd7d7bad6134`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cbvf_safety_tr.py`](src/verify_cbvf_safety_tr.py), [`lean/CbvfSafetyTr.lean`](lean/CbvfSafetyTr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manuel Hess, Matthew Kim, Dylan Hirsch, Azra Begzadic, Jorge Cortes, Soeren Hohmann, Sylvia Herbert ([arXiv:2612.06244](https://arxiv.org/abs/2612.06244), *How and Why to Train Your Control Barrier-Value Function*) study How and Why to Train Your Control Barrier-Value Function.

## Our Verified Contribution

1. **Universal Discrete-Time CBVF Forward Invariance proving if `0 <= h0`, decay factor `0 <= S - a`, positive scale `1 <= S`, and barrier inequality `(S - a) * h0 <= S * h1` holds in `Int`, then the next state stays safely inside the invariant set `0 <= h1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Control Barrier-Value Function Discrete-Time Forward-Safety Invariance) (Python `0/0/0`, `50fdcd7d7bad6134`):** exact-Q/integer verification.
