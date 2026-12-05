# Bloch-Regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures (arXiv:2608.29587)

- **Authors:** Honghuai Fang, Zekun Chen
- **Core Results:**
  - **Principal-Part & Residue Theorem (`Theorem thm:intro-main-principal-part`):** From a finite cyclotomic presentation `xi = sum a_z [z]_{cyc}` supported on prime-to-`p` roots in `K / Q_p`, constructs `I_{xi, p} = Z_{1/2} *_x nu_xi^x` and proves `j != -1 (mod p-1)` weight components are bounded while the exceptional component `j == -1` has at most a simple pole at `s = -1` with `Res_{s=-1} M_{I_{xi,p}, -1}(s) = (1 - p^{-1}) D_{p,K}^{[p]}(eta_xi)` and complete principal part `pp(I_{xi,p}) = D_{p,K}^{[p]}(eta_xi) pp(Z_{1/2})`.
  - **Local `K_3` Realization (`Corollary cor:intro-local-K3-realization`):** For `p > 3` and `Z_p`-coefficients, `pp(I_{xi, p}) = 0` iff `eta_xi = 0` in `K_3(K; Z_p)`, realizing `K_3(K; Z_p) ~= O_K pp(Z_{1/2})` and yielding a finite-polylogarithm criterion for the local `K_3`-class of the knot `5_2`.
- **Verification:** `verify_bloch_reg_iwasawa_k3.py` + `BlochRegIwasawaK3.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).