# Improving early warning in network dynamics by adding designed dynamical noise: Constructive Lean 4 Universal Early-Warning Sensitivity Gain proving structured noise that lifts per-window susceptibility `sBase < sDes` over `1 <= nWin` monitoring windows strictly raises cumulative warning power `nWin * sBase < nWin * sDes` by exact `nWin * (sDes - sBase)`.

- **Original Paper:** Esteban Vargas-Bernal, Naoki Masuda, [arXiv:2612.05058](https://arxiv.org/abs/2612.05058)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e532e8925a9c7749`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_net_ew_desnoise.py`](src/verify_net_ew_desnoise.py), [`lean/NetEwDesnoise.lean`](lean/NetEwDesnoise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Esteban Vargas-Bernal, Naoki Masuda ([arXiv:2612.05058](https://arxiv.org/abs/2612.05058), *Improving early warning in network dynamics by adding designed dynamical noise*) study Improving early warning in network dynamics by adding designed dynamical noise.

## Our Verified Contribution

1. **Universal Early-Warning Sensitivity Gain proving structured noise that lifts per-window susceptibility `sBase < sDes` over `1 <= nWin` monitoring windows strictly raises cumulative warning power `nWin * sBase < nWin * sDes` by exact `nWin * (sDes - sBase)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Designed Dynamical Noise Network Early-Warning Signal Gain) (Python `0/0/0`, `e532e8925a9c7749`):** exact-Q/integer verification.
