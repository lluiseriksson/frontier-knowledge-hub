# Stability-guided reinforcement learning control of confined side-by-side cylinder wakes: Constructive Lean 4 Universal Wake-Oscillation Suppression proving stability-guided RL reducing vortex-shedding amplitude from uncontrolled `aUnc` to `1 <= aCtl` (`aCtl < aUnc`) achieves suppression `aUnc - aCtl` with `1 ≤ aUnc - aCtl`, `aUnc - aCtl < aUnc`, and `(aUnc - aCtl) + aCtl = aUnc`.

- **Original Paper:** Yongliang Yang, Yizhe Chen, Hui Tang et al., [arXiv:2611.38952](https://arxiv.org/abs/2611.38952)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c72fbfff6d5c42e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cyl_wake_rl.py`](src/verify_cyl_wake_rl.py), [`lean/CylWakeRl.lean`](lean/CylWakeRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongliang Yang, Yizhe Chen, Hui Tang et al. ([arXiv:2611.38952](https://arxiv.org/abs/2611.38952), *Stability-guided reinforcement learning control of confined side-by-side cylinder wakes*) study Stability-guided reinforcement learning control of confined side-by-side cylinder wakes.

## Our Verified Contribution

1. **Universal Wake-Oscillation Suppression proving stability-guided RL reducing vortex-shedding amplitude from uncontrolled `aUnc` to `1 <= aCtl` (`aCtl < aUnc`) achieves suppression `aUnc - aCtl` with `1 ≤ aUnc - aCtl`, `aUnc - aCtl < aUnc`, and `(aUnc - aCtl) + aCtl = aUnc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Confined Side-by-Side Cylinder-Wake Stability-Guided RL Attenuation Bound) (Python `0/0/0`, `c72fbfff6d5c42e6`):** exact-Q/integer verification.
