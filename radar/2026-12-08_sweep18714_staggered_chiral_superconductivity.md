# Sweep #18714 — Staggered D_2 Chiral-Chain Zeeman Invariance & Cooper Form-Factor Sum Rules (`arXiv:2612.09754`, Cycle #1597)

- **Date:** 2026-12-08
- **Paper:** *Locally noncentrosymmetric superconductivity from staggered chirality*, `arXiv:2612.09754` (`Theoretical Condensed Matter Physics, Superconductivity & Multipoles (cond-mat.supr-con)`)
- **Contribution:** [#17447 — `contributions/2026-12-08_staggered_chiral_superconductivity/NOTE.md`](../contributions/2026-12-08_staggered_chiral_superconductivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18744` | **Lemma ID:** `LEM-2026-12-08-333316956`
- **Verification:** **CLEAN PASS** — python -W error verify_staggered_chiral_superconductivity.py -> CHECKS=211/211, OVERALL: ALL PASS; lean -DwarningAsError=true StaggeredChiralSuperconductivity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `1fb8582cef5cf1479cb712a1f20b4a5f49ec7d24a6d1d75e1b56b16da6d6c543`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational-Pythagorean characteristic polynomial verification of 2x2 spin blocks showing Zeeman field h cancels identically from the staggered SOI splitting gap 2*sqrt(T_p^2 + G_p^2)
Exact unitary spectral weight sum rule (1+eta)^2/4 + (1-eta)^2/4 + 2*(1-eta^2)/4 = 1 over all Cooper pairing channels and pure-SO nodal-line vanishing at T_p = 0
Exact quasi-1D asymmetric Brillouin-zone k-mesh checks (8x8x128 = 8,192 vs 16x16x256 = 65,536) and Cmme space group chain-chirality parameter regimes
