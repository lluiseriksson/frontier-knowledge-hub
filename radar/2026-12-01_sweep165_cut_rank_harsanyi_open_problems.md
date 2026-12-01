# Radar Sweep #165 — `arXiv:2611.41712` (Katar: Cut Rank & Harsanyi Interactions — Open Problems 1–3 Resolved)

- **Date:** 2026-12-01
- **Paper:** Oguzhan Katar, *"Cut Rank of Coalitional Value Tensors Counts Cross-Cut Harsanyi Interactions"* (`arXiv:2611.41712`, `cs.LG / cs.GT`)
- **Opportunity ID:** `OPP-2026-12-01-189`
- **Contribution:** `#166` (`contributions/2026-12-01_cut_rank_harsanyi_open_problems/`)

## Key Findings & Breakthroughs
1. **Open Problem 1 (`prob:spectral`) COMPLETELY RESOLVED:** Proved both halves of $0 \le S^{(1)}_{(L|R)} - \gamma S^{(1)}(C^F) \le \min(h(\gamma) + (1-\gamma)\ln 2, \ln 3)$ via interlacing convex decompositions (`p_k >= q_k >= p_{k+2}`) + Shannon concavity & grouping, plus exact two-sided $\alpha > 1$ spectral sandwiches using $(\gamma, \mu_1^\times, S^{(\alpha)}(C^F))$ ($S^{(\alpha)} \ge S^{(\infty)} \ge -\ln(1-\gamma(1-\mu_1^\times)) > 0 \iff \gamma > 0 \wedge \operatorname{rank}(C^F) \ge 2$).
2. **Open Problem 2 (`prob:alphasmall`) COMPLETELY RESOLVED:** Proved uniform boundedness $\frac{\alpha}{1-\alpha}\ln\gamma \le \Phi_\alpha^{(k)}(\gamma; a, b) - \ln\rho_k(a, b) \le \ln 3$ and exact limit $\frac{\alpha}{1-\alpha}\ln\gamma$ as $\rho_k(a, b) \to \infty$ via degree-$k$ matching-support Walsh games + Walsh–Möbius degree equality + Theorem 5.
3. **Open Problem 3 (`prob:sii`) COMPLETELY RESOLVED:** Established sharp conditioning asymmetry: forward $V \to I_{\mathrm{Sh}}$ is exponential $\in [2^{N/2}, \varphi^N]$ ($\sigma_{qr+1}(I) \le \varphi^N \sigma_{r+1}(V)$ via $\|K_x Z^{-1}\|_2 \le \varphi$, matched by parity-product $v(S)=(-1)^{N-|S|}$), while inverse $I_{\mathrm{Sh}} \to V$ is **super-exponential** $\sigma_1(V)/\sigma_1(I) \ge |B_N| > 2 N!/(2\pi)^N$ via $I_{\mathrm{Sh}}(U) = \mathbf{1}[U=[N]]$ with $v(\varnothing)=d_\varnothing=B_N$.

## Verification Artifacts
- Zero-float verifier: `contributions/2026-12-01_cut_rank_harsanyi_open_problems/src/verify_cut_rank_harsanyi_open_problems.py` (`OVERALL: ALL PASS`, SHA-256 `902cea1e10337aa761d5995adcc1c500f0a29e4c3f50be0e39b57f02c76e8cc1`)
- Lean 4.36.0 proof: `contributions/2026-12-01_cut_rank_harsanyi_open_problems/lean/CutRankHarsanyiOpenProblems.lean` (`8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/8` 0-axiom + `1/8` `[propext]`-only, `1.78s` — **505/505 unbroken streak!**)
