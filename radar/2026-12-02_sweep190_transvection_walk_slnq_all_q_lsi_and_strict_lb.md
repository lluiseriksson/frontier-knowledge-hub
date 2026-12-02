# Radar Sweep #190 — All-q SL_n(F_q) Log-Sobolev Constant, Strict Lower Bounds & Erdos-Borwein Refinement (arXiv:2611.41115)

- **Target:** Xumin Wang, *The Asymptotically Sharp logarithmic Sobolev Constant for the All-Transvection Walk on GL_n(F_2)* (arXiv:2611.41115).
- **Contribution #181:** `contributions/2026-12-02_transvection-walk-slnq-all-q-lsi-erdos-borwein-and-strict-lower-bound/`
- **Opportunity:** `OPP-2026-12-02-214`
- **Key Results:**
  1. Shatters Remark 2.5's q=2 barrier via 2n-step quotient-fiber filtration + GL_n(F_q) x SL_n(F_q) conjugation-translation averaging: C_LS(SL_n(F_q)) <= log|SL_n(F_q)| + O((log q)/q) uniformly (< 2.66 QF, < 2.03 Hybrid at large n; vanishes as q -> inf even at n = 2).
  2. Universal strict lower bound C_LS(SL_n(F_q)) > log|SL_n(F_q)| for all n >= 2, q >= 2 via f_eps = 1_e + eps * 1_T with exact internal degree k_T = 2q^{n-1} - q - 2; upgrades GL_2(F_2) = S_3 (K_{3,3}) from ln 6 = 1.791759 to > 2.074413 (closing > 47.5% of Wang's gap).
  3. Exact 3-term Erdos-Borwein & Euler expansion for q = 2 with pure-Q intervals E_2 in (1.606695, 1.606696), C_Euler in (1.242062, 1.242063), K_log in (2.055838, 2.055839).
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: 5c29fdc343112771`, `0.58s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `1.78s`).
