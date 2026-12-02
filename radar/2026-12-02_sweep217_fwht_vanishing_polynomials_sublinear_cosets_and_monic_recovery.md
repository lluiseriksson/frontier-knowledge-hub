# Radar Sweep #217: Vanishing Polynomials via FWHT Over $GF(2^m)$: Explicit $L_0 = 0$ Repair, Sublinear Active-Coset Pruning $O(\min(2^m, |E|^2)\log|E|)$, Monic $s_\tau$-Subtraction & Shortened-RS Fix (`arXiv:2611.39008`)

- **Date:** 2026-12-02 (MSI `knowledge-scout`, Wave O)
- **Target & Attribution:** Nianqi Tang, Yunghsiang S. Han & Chao Chen, *Computing Vanishing Polynomials with Fast Walsh-Hadamard Transforms*, `arXiv:2611.39008v1`
- **Contribution:** `contributions/2026-12-02_fwht-vanishing-polynomials-l0-repair-sublinear-active-cosets-and-monic-stau-recovery/`
- **Highlights:** Explicit `L_0 := 0` repair (and exact `L_0`-invariance when `T_r = 0`) + `Algorithm 1` line 880 index fix; active-coset pruning tightening `Algorithm 2` from `O(2^m * tau)` to `O(min(2^m, |E|^2) * tau)` (strictly sublinear in `2^m` whenever `|E| = o(2^{m/2})`), plus zero-FWHT constant-shift shortcut for full cosets; monic `s_tau`-subtraction theorem eliminating evaluation at `w_{2^tau}` and the extended IFFT (standard `2^tau`-point IFFT on `P_0` alone recovers `Lambda(x)` even at boundary `|E| = 2^tau`); and shortened-RS subspace-restriction repair eliminating the exact `2^{m-r}x` full-field overhead.
- **Verification:** Zero-float exact `GF(2^m)` Python (`0.21s`, `AST 0/0/0`, `SHA256-16: bc637ecf2f2ed0d5`) + 7/7 Lean 4.36.0 (`0 Classical.choice`, `1.5s`).
