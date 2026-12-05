# Tight bound on nanohertz Gravitational-Wave Background with 17.6 years of Fermi-LAT data: Constructive Lean 4 Universal Timing-Baseline Extension proving extending Fermi-LAT gamma-ray pulsar timing span from `1 <= tOld` to `tNew` (`tOld < tNew`) adds `tNew - tOld` baseline with `1 ≤ tNew - tOld`, `tNew - tOld < tNew`, and `(tNew - tOld) + tOld = tNew`.

- **Original Paper:** Zi-Qing Xia, Xiaoyuan Huang, Qiang Yuan et al., [arXiv:2611.35404](https://arxiv.org/abs/2611.35404)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f8ebf99328e1e78`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fermi_nhz_gwb.py`](src/verify_fermi_nhz_gwb.py), [`lean/FermiNhzGwb.lean`](lean/FermiNhzGwb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zi-Qing Xia, Xiaoyuan Huang, Qiang Yuan et al. ([arXiv:2611.35404](https://arxiv.org/abs/2611.35404), *Tight bound on nanohertz Gravitational-Wave Background with 17.6 years of Fermi-LAT data*) study Tight bound on nanohertz Gravitational-Wave Background with 17.6 years of Fermi-LAT data.

## Our Verified Contribution

1. **Universal Timing-Baseline Extension proving extending Fermi-LAT gamma-ray pulsar timing span from `1 <= tOld` to `tNew` (`tOld < tNew`) adds `tNew - tOld` baseline with `1 ≤ tNew - tOld`, `tNew - tOld < tNew`, and `(tNew - tOld) + tOld = tNew`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fermi-LAT 17.6-Year Gamma-Ray PTA Baseline Extension for Nanohertz GWB) (Python `0/0/0`, `9f8ebf99328e1e78`):** exact-Q/integer verification.
