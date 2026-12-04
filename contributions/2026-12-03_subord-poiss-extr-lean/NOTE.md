# Poisson processes governed by Inverse extremal processes with continuous time: Constructive Lean 4 Universal overdispersion equivalence proving total variance `mu + v_sub` of a subordinated Poisson process strictly exceeds its homogeneous-Poisson equidispersed baseline `mu` (`mu < mu + v_sub`) IFF random-time variance `1 <= v_sub`

- **Original Paper:** Pavlina K. Jordanova, Kosto V. Mitov, [arXiv:2612.01941](https://arxiv.org/abs/2612.01941)
- **Date (UTC):** 2026-12-04T04:50:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`278aa9db6888d8d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subord_poiss_extr.py`](src/verify_subord_poiss_extr.py), [`lean/SubordPoissExtr.lean`](lean/SubordPoissExtr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pavlina K. Jordanova, Kosto V. Mitov ([arXiv:2612.01941](https://arxiv.org/abs/2612.01941), *Poisson processes governed by Inverse extremal processes with continuous time*) study Poisson processes governed by Inverse extremal processes with continuous time.

## Our Verified Contribution

1. **Universal overdispersion equivalence proving total variance `mu + v_sub` of a subordinated Poisson process strictly exceeds its homogeneous-Poisson equidispersed baseline `mu` (`mu < mu + v_sub`) IFF random-time variance `1 <= v_sub` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inverse-Extremal Subordinated Poisson Process Strict Overdispersion Criterion) (Python `0/0/0`, `278aa9db6888d8d0`):** exact-Q/integer verification.
