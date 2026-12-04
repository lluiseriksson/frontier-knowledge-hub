# Sweep #4693 — $p$-Adic Higher Green Functions and Heights on Shimura Curves (`arXiv:2612.06009`, Cycle #319)

- **Date:** 2026-12-04
- **Authors & Paper:** Paolo Bordignon & Hazem Hassan, *$p$-adic higher Green functions and heights on Shimura curves*, `arXiv:2612.06009` (`math.NT`)
- **Contribution:** [#4591 — `contributions/2026-12-04_padic_higher_green_shimura/NOTE.md`](../contributions/2026-12-04_padic_higher_green_shimura/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4716` | **Lemma ID:** `LEM-2026-12-04-333315679`
- **Verification:** **CLEAN PASS** (minor draft TODO comments & intermediate `2^n` display before $\mathrm{Tr}_{\mathbb{Q}_{p^2}/\mathbb{Q}_p}=2$ in Thm 6.17 proof) — pure-stdlib zero-float exact $\mathbb{Q}(z,x,w_1,w_2)$ verifier `OVERALL: ALL PASS` (`87 ms`, SHA-256 `21f637916391c0dc18114c2689ba6b578fc018e57e6fc70d24380b9341c8cbbd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Filtered $(\varphi,N)$-Modules & Bruhat–Tits Cocycles (`Section 4`, `T1`–`T6`):** Meyer–Vietoris / Cech hypercohomology on $X_\Gamma^{\mathrm{an}}$ decomposes $\Hdr$ cleanly into slope-$m$ and slope-$(m+1)$ summands with $\Fil^j \perp \Fil^{n+2-j}$ under Poincar\'e duality (`Propositions 4.5–4.8`).
2. **Vector-Valued Poincar\'e Series & $\beta(F)$ Telescoping (`Section 6`, `T7`–`T9`):** Verified $\frac{d}{dz}\beta(F)(z)=F^{(n+1)}(z)(X-zY)^n$ (10 checks) and exact $(n+1)$-st rational-log derivative $\frac{d^{n+1}}{dz^{n+1}} F_{i,j} = \frac{(w_1-w_2)^{m+1}}{(z-w_1)^{i+1}(z-w_2)^{j+1}}$ across all $i+j=2m$, $m\le 3$ (16 checks).
3. **Appendix A Legendre Primitives & Cross-Ratio Involution (`Appendix A` & `Prop. 6.13`, `T10`–`T13`):** Exact pole cancellation of `eq:actually_poly` into polynomial $2W_{m-1}(x)$ ($\deg\le m-1$) and exact ODE $(1-x^2)Q_m''-2xQ_m'+m(m+1)Q_m=0$ for $m=0..4$ (5 checks), plus $\gamma w_2 = 1-2u$ cross-ratio relation.
4. **$p$-Adic Gross–Kohnen–Zagier Height Pairing (`Section 7`, `T14`–`T20`):** Verified prefactor $2^{n+2}$ / $D^{m/2}\mathcal{P}_m(n_x/\sqrt{D})\in\mathbb{Q}$ parity rationality ($m=0..5$) and global Kummer height character sum cancellation.
