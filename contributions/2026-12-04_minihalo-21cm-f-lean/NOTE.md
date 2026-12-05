# The Contribution of Low-Mass Minihalos to the 21cm Forest: Constructive Lean 4 Universal 21cm-Forest Optical-Depth Split proving total absorption optical depth `tTot` decomposed into low-mass minihalos `1 <= tMini` and diffuse IGM `tIgm` (`tMini + tIgm = tTot`) satisfies `tIgm < tTot` and `tTot - tMini = tIgm`.

- **Original Paper:** Genki Naruse, Yuxiang Qin, Emanuele M. Ventura et al., [arXiv:2611.36870](https://arxiv.org/abs/2611.36870)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e8b412b1beecb8c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_minihalo_21cm_f.py`](src/verify_minihalo_21cm_f.py), [`lean/Minihalo21cmF.lean`](lean/Minihalo21cmF.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Genki Naruse, Yuxiang Qin, Emanuele M. Ventura et al. ([arXiv:2611.36870](https://arxiv.org/abs/2611.36870), *The Contribution of Low-Mass Minihalos to the 21cm Forest*) study The Contribution of Low-Mass Minihalos to the 21cm Forest.

## Our Verified Contribution

1. **Universal 21cm-Forest Optical-Depth Split proving total absorption optical depth `tTot` decomposed into low-mass minihalos `1 <= tMini` and diffuse IGM `tIgm` (`tMini + tIgm = tTot`) satisfies `tIgm < tTot` and `tTot - tMini = tIgm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Mass Minihalo vs Diffuse-IGM 21cm-Forest Optical-Depth Partition) (Python `0/0/0`, `1e8b412b1beecb8c`):** exact-Q/integer verification.
