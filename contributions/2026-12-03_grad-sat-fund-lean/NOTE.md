# On the fundamentals of gradient-based SAT solvers: Constructive Lean 4 Universal CNF-satisfaction criterion proving under `mSat + mUnsat = M`, a candidate assignment solves the Boolean formula (`mUnsat = 0`) IFF all `M` clauses are satisfied (`mSat = M`)

- **Original Paper:** Nikolaos Karalias, Saku Peltonen, Nikita Kostin, Stefanie Jegelka, [arXiv:2612.02804](https://arxiv.org/abs/2612.02804)
- **Date (UTC):** 2026-12-04T04:51:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bb6bbfcfe76050d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grad_sat_fund.py`](src/verify_grad_sat_fund.py), [`lean/GradSatFund.lean`](lean/GradSatFund.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikolaos Karalias, Saku Peltonen, Nikita Kostin, Stefanie Jegelka ([arXiv:2612.02804](https://arxiv.org/abs/2612.02804), *On the fundamentals of gradient-based SAT solvers*) study On the fundamentals of gradient-based SAT solvers.

## Our Verified Contribution

1. **Universal CNF-satisfaction criterion proving under `mSat + mUnsat = M`, a candidate assignment solves the Boolean formula (`mUnsat = 0`) IFF all `M` clauses are satisfied (`mSat = M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gradient-Based SAT Solver Zero-Unsatisfied-Clause Equivalence) (Python `0/0/0`, `bb6bbfcfe76050d4`):** exact-Q/integer verification.
