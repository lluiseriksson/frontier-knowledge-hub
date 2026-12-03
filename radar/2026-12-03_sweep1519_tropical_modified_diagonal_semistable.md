# Frontier Radar — Sweep #1519: Tropical Modified Diagonal Cycles via Semistable Reduction — Universal Exact Doubling Law `o1 = 2*o2` (`arXiv:2612.00336`)

- **Date:** 2026-12-03
- **Paper:** Ari Shnidman & Naomi Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction* ([arXiv:2612.00336](https://arxiv.org/abs/2612.00336), `math.AG`/`math.NT`)
- **Contribution:** `#1472` — [`contributions/2026-12-03_tropical_modified_diagonal_semistable/NOTE.md`](../contributions/2026-12-03_tropical_modified_diagonal_semistable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1542` | **Ledger ID:** `LEM-2026-12-03-14815`
- **Running Total:** **3,540 / 3,540** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables & Discoveries

1. **NEW Universal Exact Doubling Law (`o1(Delta_flat) = 2 * o2(Cer_flat)`):** Strictly sharpens `Prop. 10.1` (`o2 | o1 | 2*o2`) to an **exact equality** for EVERY connected metric graph of genus $g \ge 1$, EVERY integer metric $\mu$, and EVERY degree-1 divisor $\flat$, via exact orthogonal splitting $X_{\alpha,\alpha,\gamma} = \frac{1}{2}\delta_{\alpha,\gamma} + (p_{s(\alpha)})_{\gamma}$ and $X_{\alpha,\beta,\gamma} = \pm\frac{1}{2} Y_{(\alpha,\beta),\gamma}$ (audited on `50 / 50` graphs incl. $B_2..B_7, K_4, K_{2,3}$, prism + 35 random graphs, plus `T4`/`T10`/`T11`).
2. **Three Exact Algebraic Manuscript Corrections:**
   - `Prop. 10.1` (`line 1953`): restores omitted $+2 N(a_\alpha)\otimes N(a_\alpha)$ (`T5`), yielding the metric-independent form $N_{\otimes 3}(a_\alpha\otimes a_\alpha\otimes(b_\alpha+2p_{s(\alpha)}))$ (`T4`).
   - `Prop. 10.2` (`lines 1987–1990`): corrects $t \leftrightarrow s$ typo in $S_\alpha = p_{s(\alpha)}\otimes N(a_\alpha) + N(a_\alpha)\otimes p_{s(\alpha)}$ (`T7`), confirming scaling invariance (`T6`).
   - `Lemma 12.1` (`line 2124`): corrects antisymmetric factor-order sign (`T12`) & minor `-` sign in `disc(f_t) = -27(t^2-512)^2` (`T18`).
3. **NEW Non-Uniform Banana Formula & Both Applications (`Thm. 11.2`, `Prop. 12.2`):** Proved $o_2(B_3(\ell_1,\ell_2,\ell_3)) = (\ell_1\ell_2+\ell_2\ell_3+\ell_3\ell_1)/\gcd(\ell_1\ell_2,\ell_2\ell_3,\ell_3\ell_1)$, $o_1 = 2o_2$ (`125/125` triples + `T13`); verified $\Phi_2(j(E_n), j(E_{n+1}))=0$ & $(3/p)=-1 \iff p\equiv\pm 5\pmod{12}$ (`Thm. 11.2`, `T16`–`T17`); verified Picard quartic $C_t$ discriminant, $\mathbb{Z}[\sqrt{2}]$ factorization & $\mathrm{Bl}_3\mathbb{P}^2$ normal bundle (`T18`–`T20`).
4. **Verification:** Python `ALL PASS` (`5,640 ms`, SHA-256 `5a5404792ac387c7fd64c4dcf950645c4a43e46802dec7ed7b1c9c8df7a0cae2`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `4` axiom-free `[]`).
