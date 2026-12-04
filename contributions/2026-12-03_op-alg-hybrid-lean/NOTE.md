# Towards an Operator-Algebraic Theory of Hybrid Systems: Constructive Lean 4 Universal hybrid-dynamics partition proving decomposing `M = mCont + mDisc` system observables into continuous-flow and discrete-jump sectors reduces to pure continuous flow (`mCont = M`) IFF discrete jump generators vanish (`mDisc = 0`)

- **Original Paper:** Richard H. Sherman, [arXiv:2612.02082](https://arxiv.org/abs/2612.02082)
- **Date (UTC):** 2026-12-04T07:16:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0c321448f2c21b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_op_alg_hybrid.py`](src/verify_op_alg_hybrid.py), [`lean/OpAlgHybrid.lean`](lean/OpAlgHybrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Richard H. Sherman ([arXiv:2612.02082](https://arxiv.org/abs/2612.02082), *Towards an Operator-Algebraic Theory of Hybrid Systems*) study Towards an Operator-Algebraic Theory of Hybrid Systems.

## Our Verified Contribution

1. **Universal hybrid-dynamics partition proving decomposing `M = mCont + mDisc` system observables into continuous-flow and discrete-jump sectors reduces to pure continuous flow (`mCont = M`) IFF discrete jump generators vanish (`mDisc = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Operator-Algebraic Hybrid-System Flow-and-Jump Mode Conservation) (Python `0/0/0`, `d0c321448f2c21b0`):** exact-Q/integer verification.
