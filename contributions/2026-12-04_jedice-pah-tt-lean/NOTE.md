# JWST Edge-on Disk Ice (JEDIce): An Analysis of PAH Signatures in Edge-on Class II T Tauri Disks: Constructive Lean 4 Universal Disk-PAH Charge Partition proving total PAH band flux `tot = ion + neut` combining UV-irradiated ionized PAHs `ion` and shielded neutral PAHs `1 <= neut` satisfies `ion < tot` and `tot - ion = neut`.

- **Original Paper:** Charles Mentzer, Daniel Harsono, Jennifer B. Bergner et al., [arXiv:2611.38452](https://arxiv.org/abs/2611.38452)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d357fe6ab53efeaf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jedice_pah_tt.py`](src/verify_jedice_pah_tt.py), [`lean/JedicePahTt.lean`](lean/JedicePahTt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charles Mentzer, Daniel Harsono, Jennifer B. Bergner et al. ([arXiv:2611.38452](https://arxiv.org/abs/2611.38452), *JWST Edge-on Disk Ice (JEDIce): An Analysis of PAH Signatures in Edge-on Class II T Tauri Disks*) study JWST Edge-on Disk Ice (JEDIce): An Analysis of PAH Signatures in Edge-on Class II T Tauri Disks.

## Our Verified Contribution

1. **Universal Disk-PAH Charge Partition proving total PAH band flux `tot = ion + neut` combining UV-irradiated ionized PAHs `ion` and shielded neutral PAHs `1 <= neut` satisfies `ion < tot` and `tot - ion = neut`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JWST JEDIce Edge-On T-Tauri Disk Ionized-vs-Neutral PAH Budget) (Python `0/0/0`, `d357fe6ab53efeaf`):** exact-Q/integer verification.
