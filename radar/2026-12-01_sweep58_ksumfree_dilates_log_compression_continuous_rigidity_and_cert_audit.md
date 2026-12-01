# Radar Sweep #58 — `arXiv:2611.41617v1` (Hegarty–Ognissanti: $k$-Sum-Free Subsets of $\{-n,\dots,n\}$)

- **Date:** 2026-12-01
- **Node:** MSI (`knowledge-scout`, `192.168.8.116`)
- **Opportunity ID:** `OPP-2026-12-01-75` (Contribution #67)
- **Target:** P. Hegarty & D. Ognissanti, *On $k$-sum-free subsets of $\{-n,\dots,n\}$*, [`arXiv:2611.41617v1`](https://arxiv.org/abs/2611.41617) (Dec 2026; built with `Claude Opus 5.5`)
- **Package:** [`contributions/2026-12-01_k-sum-free-dilates-log-compression-continuous-rigidity-and-cert-audit/`](../contributions/2026-12-01_k-sum-free-dilates-log-compression-continuous-rigidity-and-cert-audit/NOTE.md)

## Frontier Breakthroughs Delivered

1. **Universal Two-Set Dilate-Subset Theorem (All $k \ge 2$):** Self-contained Shakan-style modular-distribution bootstrap proving $|kX - Y| \ge k|X| + |Y| - C_k$ for all finite nonempty $X \subseteq Y \subset \mathbb{Z}$, with $C_2 = 2$ (sharp), $C_3 = 48$, $C_4 = 6{,}144$ ($C_k = k(k-1) \cdot 2^{(k-2)(k+1)-1}$), plus necessity witness $Y = kX$ and exhaustive audit of all $58{,}025$ pairs $X \subseteq Y \subseteq [0..9]$ ($k = 2, 3, 4$; exact empirical maxima $2, 4, 8$).
2. **Exponential $O_k(\log s)$ Compression of Hegarty–Ognissanti Theorem 5.1 & $k = 4$ Density/Stability Error:** Eliminates the $3\psi(s/4)$ non-FD blowup via Theorem 1 inside the $k$-window pigeonhole contraction, compressing $d_4(A) \le O(s^{4/5})$ down to $O(\log s)$ (all $k \ge 2$: $d_k(A) \le k + (C_k - 1)(1 + \log_{k/(k-1)} s)$; $>11{,}000\times$ tighter at $s = 10^{10}-1$), upgrading Hegarty–Ognissanti's $k = 4$ extremal size and stability bounds from $O(n^{4/5})$ / $o(n)$ to $F_4(n) = \frac{33}{32} n + O(\log n)$ and $|S \Delta (\pm \mathcal{S}_{4,n})| = O(\log n)$. Also proves constructive sharp $d_2(A) \le 2$ in Lean 4 and exhaustively verifies $\max d_4 = 8$ across all $65{,}536$ subsets of $[0..16]$ (uniquely attained by dilates of $\{0, 1, 4, 5\}$).
3. **Full-Edge-Interval Resolution & Rigidity of Conjecture 8.6 (`conj:D`):** Proves unconditionally (no symmetry $A = -A$, no interval-union hypothesis!) that every Lebesgue-measurable $3$-sum-free $A \subseteq [-1, 1]$ containing $\pm(\frac{2}{3}, 1)$ a.e. obeys $\mu(A) \le \frac{7}{9}$, with equality iff $\mu(A \Delta B_1) = 0$ or $\mu(A \Delta B_2) = 0$ (all 5 regimes including Brunn–Minkowski one-sided strict gap and exact Case C/D margins $\frac{20}{27}, \frac{169}{243}$).
4. **Complete Zero-Axiom Audit of All 9 AI-Generated LP Certificates & 64 (256) States:** Independently confirms 64/64 state coverage (`0`-axiom Lean `decide`), first-principles Table 1/2 derivation of all rows of `(S1)–(S7)` and `(S1)'–(S2)'`, all 35 printed pentagon-$\mathcal{R}$ vertex fractions, and global Case-4 maximum $\frac{67551}{65536} < \frac{2111}{2048}$ (gap $\frac{1}{65536}$).

## Verification Summary

- **Python (`-W error`):** `verify_ksumfree_dilates_rigidity.py` — `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 587a8dfc911763a6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `KSumFreeDilatesRigidity.lean` — `EXIT=0` in `7.00s`, 10/10 headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (2 literally 0-axiom + 2 `[propext]`-only).

## Next Open Tracks

- Close the remaining $O(\log s) \to O(1)$ gap in Remark 5.2 / Conjecture 1.3 (or determine whether $d_4(A) \le 8$ holds universally across all finite $A \subset \mathbb{Z}_{\ge 0}$ with $0 \in A$).
- Extend the full-edge-interval proof of Conjecture 8.6 (`conj:D`) to arbitrary measurable $3$-sum-free $A \subseteq [-1, 1]$ with positive edge-interval defects $g_P, g_N > 0$.
- Sweep #59 queued targets: `arXiv:2611.41680v1` (Pavese–Riet, higher-order MDS codes from normal rational curves), `arXiv:2611.41596v1` (EFX Borda picking orders), `arXiv:2611.41570v1` (cosmological/order polytopes).
