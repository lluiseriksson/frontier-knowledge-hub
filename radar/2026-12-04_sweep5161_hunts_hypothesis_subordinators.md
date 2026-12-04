# Sweep #5161 — Hunt's Hypothesis for Subordinators Between Two Powers (`arXiv:2612.04954`, Cycle #350)

- **Date:** 2026-12-04
- **Paper:** *Hunt's hypothesis for subordinators between two powers and for independent sums*, `arXiv:2612.04954` (`math.PR`)
- **Contribution:** [#5015 — `contributions/2026-12-04_hunts_hypothesis_subordinators/NOTE.md`](../contributions/2026-12-04_hunts_hypothesis_subordinators/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5186` | **Lemma ID:** `LEM-2026-12-04-333315710`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float atomic phase-recovery tower, mixed-radix cancellation, Rao threshold P_0(alpha) optimization, and Fourier energy multiplier bounds (SHA-256 `252ce4d52fa7eb21ff56169e897ca4395a77008d16200cce5fd9247c1ef94803`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Atomic Phase-Recovery Tower (`sec:atomic`)**: Exact iterated squaring tower $a_{n+1}=a_n^2$ up to $a_6=2^{32}$, prefix divisibility $a_{k+1}\mid a_n$, tail bound $a_n \sum_{k>n} a_k^{-1} \le 2/a_n$, and finite first moment $\sum a_n^{-1} < 1$.
- **Two-Power Bump Tower & Mixed-Radix Cancellation (`th:pair`, `l:cancel`)**: Exact rational construction of $(h,w,u,v,K)$ and multi-level tower $(b_n, m_n, q_n, L_n, d_n, x_n, A_n)$ across $(\alpha,\beta)\in\{(1/3,2/3),(1/2,3/4),(2/5,3/5)\}$, exact 128-state mixed-radix residue bijection, and $W_n(k) \le \frac{4\pi^2}{3}\delta^2 < \frac{1}{4}$ at $\delta\le 1/8$.
- **Logarithmic Threshold Optimization (`th:logs`, `eq:lo:optimized`)**: Exact $P_0(1/2)=23$ and $P_0(1/3)=91/3$ plus strict feasibility of all 6 parameter constraints for $(\alpha=1/2,P=24)$ and $(\alpha=1/3,P=32)$.
- **Energy Multipliers & Prescribed-Asymmetry Sums (`p:witness`, `l:theta`, `c:ratio`)**: 80 rational grid checks confirming $\min(q,q^{-1})K_1 \le K_q \le \max(q,q^{-1})K_1$, $K_q^Y \le K_q^{Y^\theta} \le \theta^{-2} K_q^Y$, and exact ratio identity $\frac{1+\theta}{1-\theta}=r$ for $\theta=(r-1)/(r+1)$.
