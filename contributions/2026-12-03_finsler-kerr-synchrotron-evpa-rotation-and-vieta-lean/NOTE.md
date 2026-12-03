# Synchrotron Ring Polarization in Finslerian Kerr Black Holes: Constructive Lean 4 Universal SO(2) EVPA Parallel-Transport Invariance, Kerr Horizon Vieta/Randers Positivity & Zero-Axiom [] Pythagorean Kernel

- **Original Paper:** Bohao Wang, Hanyu Shi, Xiaofeng Yang, Peiyang Li, Yunliang Ren, Xuwei Zhang, Jianfeng Meng, Jingze Li & Xiongwei Liu, [arXiv:2611.39865](https://arxiv.org/abs/2611.39865)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80e389ea7b61a087`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_finsler_kerr_synchrotron_pol.py`](src/verify_finsler_kerr_synchrotron_pol.py), [`lean/FinslerKerrSynchrotronPol.lean`](lean/FinslerKerrSynchrotronPol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bohao Wang, Hanyu Shi, Xiaofeng Yang, Peiyang Li, Yunliang Ren, Xuwei Zhang, Jianfeng Meng, Jingze Li, and Xiongwei Liu ([arXiv:2611.39865](https://arxiv.org/abs/2611.39865), *Polarization characteristics of synchrotron rings in Finslerian Kerr black holes and their dependence on emission conditions*) analyze parallel-transported polarized intensity and EVPA of synchrotron rings in Finslerian Kerr spacetimes.

## Our Verified Contribution

1. **Universal `SO(2)` EVPA Parallel-Transport Invariance, Kerr Horizon Vieta / Finsler-Randers Positivity & Zero-Axiom `[]` Pythagorean Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal `SO(2)` Stokes-vector rotation identity `(c*Q - s*U)^2 + (s*Q + c*U)^2 = (c^2 + s^2)*(Q^2 + U^2)` preserving linear polarized intensity under EVPA transport; (b) universal Kerr horizon Vieta laws `r_+ + r_- = 2*M`, `r_+ * r_- = a^2` and Randers metric positivity `G +- beta > 0` for `|beta| < G`; and (c) **ZERO-AXIOM `[]`** exact verification of `(6, 8)` synchrotron rotation and Kerr spin `a/M = 12/13`.
2. **15-Rotation Exact Stokes-EVPA, 7-Spin Kerr Horizon & 9-Deformation Finsler-Randers Audit (Python `0/0/0`):** Checks exact `SO(2)` invariance across 5 Pythagorean rotations, 7 rational Kerr spins, and Finsler forward/backward asymmetry.
