# Sweep #4678 — Propagation of (Strong-)Convexity by Real Martingale Diffusions (`arXiv:2612.05905`, Cycle #304)

- **Date:** 2026-12-04
- **Paper:** Julio Backhoff, Armand Ley & Clara Unterberger, *On propagation of (strong-)convexity by real martingale diffusions*, `arXiv:2612.05905` (`math.PR`)
- **Contribution:** [#4576 — `contributions/2026-12-04_martingale_diffusion_convexity/NOTE.md`](../contributions/2026-12-04_martingale_diffusion_convexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4701` | **Lemma ID:** `LEM-2026-12-04-333315664`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`16 ms`, SHA-256 `e787fb300e88242e821a33f91090a4b784dd0684f33952ca5833c02fc0b0bc1f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Finding F1 — Undefined $p=1$ Doob Maximal Bound in Lemma 2.5 Proof (Line 417) (`T1`–`T3`):** Lemma 2.5 allows all $p\ge 1$, yet line 417 applies Doob's maximal inequality with factor $(p/(p-1))^p$, which vanishes/diverges at $p=1$. Repaired by $2|u|\le 1+u^2$ (`p'=2`, Doob constant $4$).
2. **Finding F2 — Corollary 2.7 Proof Defects (Lines 504–505) (`T4`–`T6`):** (a) Line 504 prints $f-\Psi_{\mu c(t)}=(f-\Psi_\mu)+(\Psi_\mu-\Psi_{\mu c(t)})$ instead of $P_tf-\Psi_{\mu c(t)}=(P_tf-P_t\Psi_\mu)+(P_t\Psi_\mu-\Psi_{\mu c(t)})$; the printed second summand has second derivative $\mu(1-c(t))<0$ (strictly concave) whenever $c(t)>1$. (b) Line 505 inserts a stray factor $\mu$ into $c(t)\ge\mu\inf\sigma^2/\sup\sigma^2$, scaling as $\mu^2$ instead of $\mu$.
3. **Finding F3 — Horizon $T\neq 1$ Partition Error in Proposition 3.4 Step 2 (Line 1407) & Proof Guards (`T7`–`T9`):** Line 1407 omits $T$ in both $\rho_k$ and weights $1/n$ (off by $T^2$ for $\rho(s)=s$ when $T\ne 1$), plus line 570 omits $\lambda>\rho/2$ (`lam=1, rho=4` negative).
4. **Erlang Stages, Moreau Attenuation & Convex Order (`T10`–`T20`):** Constructive Bernoulli amplification, Erlang variance scaling, exact Moreau square completion `(1+lam*mu)`, Lemma 3.1 separable product cancellation, Remark 3.5 second-derivative identity, and Section 4 symmetric-kernel convexity & ordered-volatility convex order comparison.
