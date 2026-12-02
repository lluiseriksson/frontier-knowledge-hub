# Radar Sweep #373 — `arXiv:2612.00830` (Andrew Salmon — 1,500/1,500 Lean Milestone)

- **Paper:** Andrew Salmon, *The Linear Programming Exponent of Spherical Designs*, `arXiv:2612.00830`.
- **Contribution:** [NOTE.md](../contributions/2026-12-02_spherical_designs_lp_exponent_concavity_duality_sharp/NOTE.md) (Contrib #355, `OPP-2026-12-02-401`).
- **Key Results:**
  1. **Exact Analytic Small-iota Series (Sharpening Corollary C — Zero Higher Log Terms):** Proves R^des(i) - H_Bose(i/2) - (i^2/2)*ln(2/i) is real-analytic at i=0 with exact rational series -1/4*i^2 - 3/8*i^3 + 37/96*i^4 + 45/64*i^5 + 237/640*i^6 + O(i^7), eliminating Corollary C's spurious ln(1/i) factor in O(i^3*ln(1/i)).
  2. **Global Strict Concavity of BOTH R^des(i) & Yudin Gap G_Y(i) = R^des(i) - ln(1+2i) + 2-Line Monotonicity:** Exact elliptic variance Var(T_r) = 2*K^2*E*(E - k'^2*K)/pi^4; universal ell(i) > 1/D^2 gives 2-line proof of G_Y'(i) > 0; two-regime proof (ell<=12 via pi^2/6 > 8/5 & e^8 < 3125; ell>12 via m^2 <= 4^m & 60*e^-12 < 1/8) proves ell*Var < D^2/2 => (R^des)''(i) < -ell < -1/D^2 => G_Y''(i) < 0 and 4*K'*E*(E-k'^2*K) < pi*(2E-k'^2*K) for all k in (0,1).
  3. **Exact Modular / Legendre Duality & Self-Dual Lemniscate Point (k=1/sqrt(2)):** ell*ell' = pi^2, ell*D^2 + ell'*D'^2 = 1 + K*K'/pi, k*s + k'*s' = 1 - pi/(2*K*K'); zero-float AGM certification of K_sd=1.854074677, iota_sd=0.077326107, R_sd=0.173239484, s_sd=0.383996755.
  4. **Elementary Two-Sided Entropy Sandwich & Exact Crossing:** H_2(i(1+i)/2) < R^des(i) < H_Bose(i(1+i)/2) on (0, (sqrt(5)-1)/2), strictly beating dimension bound H_Bose(i) on (0,1) and beating BOTH H_Bose(i/2) & ln(1+2i) across their crossing iota_x in (0.194003, 0.194004).
- **Verification:** Pure-stdlib zero-float Python (`OVERALL: ALL PASS`, SHA-256 `bee05ee7e1cc9f6a`) + Lean 4.36.0 `20/20` (`-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, 10 axiom-free; **1,500/1,500 milestone!**).
