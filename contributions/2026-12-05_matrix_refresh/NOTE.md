# arXiv:2611.04876 — Leakage-Resilient Computation via Matrix Refreshing

- **Authors:** Stefan Dziembowski, Sebastian Faust
- **arXiv:** `2611.04876` (`cs.CR`, Nov 2026; formalized in Lean 4)
- **Role in Hub:** Proves continual local leakage security of multiplicative matrix refreshing $(L_i, R_i) = (L_{i-1} M_i, M_i^{-1} R_{i-1})$ over $\mathrm{GL}(n, \mathbb{F}_2)$ without any leak-free hardware components, yielding statistical distance $\le C T 2^{6\lambda - n/9}$ across $T$ refreshes and Boolean circuit compilation error $\le C S 2^{18\lambda - n/27}$.

## Exact Verified Highlights
1. **Encoding Fibers & Exact $\mathrm{GL}(n, \mathbb{F}_2)$ Freshness (`Lemma lem:fresh`, `app:prelim-counting`):**
   - Enumerated all matrices in $\mathrm{GL}(2, \mathbb{F}_2)$ (`6` matrices) and $\mathrm{GL}(3, \mathbb{F}_2)$ (`168` matrices) alongside all nonzero inner-product pairs $\Omega_0, \Omega_1$ (`(3, 6)` for $n=2$ and `(21, 28)` for $n=3$).
   - Verified $(l M) \cdot (M^{-1} r) = l \cdot r$ everywhere, uniform marginals, $p_0 = \frac{N-2}{2(N-1)} \ge \frac{1}{3}$ for all $N \ge 4$, and exact uniform fiber hitting (`6/3=2, 6/6=1` for $n=2$, `168/21=8, 168/28=6` for $n=3$).
2. **Gram Variance Under Random Invertible Refresh (`Lemma lem:refresh-Gram-variance`):**
   - Verified exact off-diagonal pair covariance $-\frac{1}{q(q-1)}\sum_{\ell'}\langle\widehat g_\ell(\ell'),\widehat g_{\tilde\ell}(\ell')\rangle$ and exact Gram variance identity (`eq:invertible-Gram-identity`, $\mathrm{Var} = 100718/1620675 \le \mathrm{upper}$ in pure $\mathbb{Q}$) across all 168 matrices of $\mathrm{GL}(3, \mathbb{F}_2)$ and all 6 matrices of $\mathrm{GL}(2, \mathbb{F}_2)$.
3. **Two-Secret Discrepancy & Factor Energies (`Lemma lem:disc`, `eq:conditional-mean-gap-L2`):**
   - Proved constructively in Lean for ALL $N \ge 4$ that $\frac{4(N-1)^2}{(N-2)^2 N} \le \frac{9}{N-2}$ ($4(N-1)^2 \le 9N(N-2)$).
   - Verified $\mathrm{Gap}(\ell) = \mathrm{AvSign}(v)(\ell)/(2p_0 p_1)$ for all $\ell \in \mathbb{F}_2^3 \setminus \{0\}$, discrepancy $|\Delta|^2 = 1/144 \le 25/48$, and entrywise factor-energy Cauchy–Schwarz bounds $F(\ell,r)^2 \le \Phi_F(\ell)\Psi_F(r)$.

## Artifacts
- `verify_matrix_refresh.py` — Pure-stdlib zero-float $\mathrm{GL}(n, \mathbb{F}_2)$ & rational linear-algebra verifier (`OVERALL: ALL PASS`, `CERT_SHA256=830e1e53658f8f95f35bcea3fe558ca1cfe5d64614a30e5054c970096cee04d5`).
- `MatrixRefresh.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
