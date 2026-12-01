# Radar #63 — Fair Drafts & Universal Borda-EFX (`arXiv:2611.41596v1`): All-$n$ Proof of Conjecture 4.4, Exact $\Theta(\sqrt{m/n})$ EF$h$X Threshold, & Nearly $4\times$ Compression of Theorem 5.4

- **Date:** 2026-12-01
- **Sweep:** `#63` (`Contribution #73`, `OPP-2026-12-01-81`)
- **Primary Source:** M. Anholcer, M. Bartkowiak, B. Bosek, J. Grytczuk, *How long can a draft be fair? Picking orders that guarantee EFX for every Borda profile*, [`arXiv:2611.41596v1`](https://arxiv.org/abs/2611.41596v1).
- **Package:** [`contributions/2026-12-01_fair-drafts-efx-conj2n-efhx-threshold-and-4x-compression/`](../contributions/2026-12-01_fair-drafts-efx-conj2n-efhx-threshold-and-4x-compression/NOTE.md)

## Headline Results
1. **Open Problem 2 (Conjecture 4.4 / `conj:2n`) — COMPLETELY RESOLVED for ALL $n \ge 3$:**
   Right-to-left strong induction from Cor. 6.2(a)+(b) forces $d_k = 2n + 1 - k$ and $u_k \le k + 1$ at $m = 2n$ (exact count $n!\,2^{n-1}$) and $d_k = 2n - k$ with unique $u_k = k + 1$ (plus singleton at turn $1$) at $m = 2n - 1$ (exact count $n!$). Machine-checked in Lean 4 (`conjecture_4_4_all_n_length_2n_and_2n_minus_1`, zero `Classical.choice`) and exhaustively verified for $K_3, K_4, K_5$.
2. **Open Problem 4 (EF$h$X Threshold) — COMPLETELY RESOLVED to Exact Order $h_{\min}(G, m) = \Theta(\sqrt{m/n})$:**
   On the $k$-fold snake $(1\cdots n\,n\cdots 1)^k$ ($m = 2kn$), identical floors $F_a = k(2kn+1)$, exact per-block lift $2n - 4$, and exact tail sum $c(D_j^{2q}) = 2q^2 n + q$ prove universal EF$h$X for $h = \lceil\sqrt{2m/n}\rceil$; generalized EF$h$X window/cut-charge proves matching $m = O(h^2 n)$, i.e. $h_{\min}(G, m) = \Omega(\sqrt{m/n})$.
3. **Nearly $4\times$ Compression of Theorem 5.4 (`17n + 153\alpha(G) -> 16n + 32\alpha(G)` & `15n + 30\alpha(G)`):**
   Our exact Count-Gap Circle Law (`16w > 3m` for all $m \ge 40$, `5w > m` for all $m \ge 101$, proved with zero square roots) + exact $U_j$-cancellation (`t = 9 -> t = 2`) + 2-interval concave quadratic Subcase 2C proof slashes the general bound from $170n - 153$ down to $48n - 32$ ($45n - 30$ for $m \ge 101$) and slashes the proved $P_3$ ceiling from **`356` down to `104`** (zero-exception `111`).
4. **Open Problem 1 ($P_3$) Audit:**
   Verifies ABBG's $m = 18$ witness `112233231223133311` with exact defects `(0, -1, -1, 0)`; leaves $19 \le m \le 104$ cleanly scoped for exact SAT/MIP/Pareto-DP closure.

## Verification Artifacts
- **Python (pure stdlib, AST `0/0/0`, `python -W error`):** [`verify_fair_drafts_efx.py`](../contributions/2026-12-01_fair-drafts-efx-conj2n-efhx-threshold-and-4x-compression/src/verify_fair_drafts_efx.py) — `OVERALL: ALL PASS`, `SHA256-16: dd65927f7cc38065`.
- **Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`):** [`FairDraftsEFXResolution.lean`](../contributions/2026-12-01_fair-drafts-efx-conj2n-efhx-threshold-and-4x-compression/lean/FairDraftsEFXResolution.lean) — 4/4 headline theorems verified.
