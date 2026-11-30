# Frontier Radar #23 — Sweep #17: Sharp Permutation-Average Division-Ring Rank, Exact Girth-20 $\mathrm{CAT}(-1)$ Threshold, & $>10^{929}$-Fold Parameter Compression for Kourovka 1.5 (`arXiv:2611.36189v1`)

- **Date (UTC):** 2026-11-30
- **Intake Node:** MSI (`knowledge-scout`, 24/7 continuous `/goal` loop)
- **Primary Source Upgraded:** Yassine Mghirbi & Michael R. Douglas, *Group algebras that are domains but embed in no division ring*, [`arXiv:2611.36189v1`](https://arxiv.org/abs/2611.36189) (Nov 2026 — full 1,470-line TeX source audited; resolving queued `OPP-2026-11-30-26`).
- **Secondary `OPP-19` Downloads Completed for Next Sweeps (#18+):**
  - [`arXiv:2611.21549`](https://arxiv.org/abs/2611.21549) (Roberto Longo, *Axioms for relative entropy* — full TeX downloaded; prime next target for 4-way axiom-independence & finite-dimensional counterexamples!).
  - [`hexagonmath.org/2611.01273v1`](https://hexagonmath.org/2611.01273v1) (*De Rham–Betti groups of abelian varieties with abelian complex multiplication*).
  - [`hexagonmath.org/2611.01223v1`](https://hexagonmath.org/2611.01223v1) (*Primitive-Product Circular Permutations over Finite Fields: The Shifts Minus One and Plus One in Sun's Conjecture*).

---

## 1. Direct Pre-Archive Contribution Built (`OPP-2026-11-30-31`, resolving `OPP-2026-11-30-26`)

**Path:** [`contributions/2026-11-30_kourovka15-sharp-rank-girth20-compression/NOTE.md`](../contributions/2026-11-30_kourovka15-sharp-rank-girth20-compression/NOTE.md)

1. **Exact Harmonic Border Bound & Sharp $n=2$ Division-Ring Permutation-Rank Theorem (Upgrading Lemma 3.1):**
   - Strictly sharpens $\mathbb{E}_\pi[\operatorname{rank}_D B^\pi]$ from $(n-1)(1 - \frac{1}{2n})$ to $(n-1) - \sum_{k=2}^{n-1}\frac{1}{n^2-k^2+1}$ for all $n \ge 2$ (deficit $O(\frac{\log n}{n}) \to 0$, forcing $\mathbb{E}[\operatorname{rank}_D Y_i^\pi] > \frac{3}{4}r$ for $r\ge 5$ and $> \frac{7}{8}r$ for $r \ge 12$).
   - Zero-axiom non-commutative `DivRing` involution theorem (`DivRing.rank1_swap_forces_neg`) proves exact sharp $n=2$ lower bounds: $\frac{4}{3}$ over every division ring of $\operatorname{char} \neq 2$ (sharp via $\{1,-1,2,-2\}\subset\mathbb{Q}$ and $\{1,-1,i,-i\}\subset\mathbb{H}_{\mathbb{Q}}$), $\frac{3}{2}$ over every non-commutative division ring of $\operatorname{char}=2$, and $\frac{5}{3}$ over every commutative field of $\operatorname{char}=2$ (exhaustive 35-subset check in $\mathbb{F}_8^*$).
2. **Exact Sharpness of Bipartite Girth $\ge 20$ ($s_{\max} = 9$) for the Right-Isosceles $\mathrm{CAT}(-1)$ Construction:**
   - **Girth-18 Impossibility Barrier (Zero Axioms):** For any leg length $L \ge \operatorname{arcosh}(3)$, $\sin^2\theta \le \frac{1}{10} < \sin^2(\pi/9)$ (proved via Chebyshev cubic $8(\frac{94}{100})^3 - 6(\frac{94}{100}) - 1 = \frac{73}{15625} > 0$), forcing $18\theta < 2\pi$ unconditionally.
   - **Exact Girth-20 Realization:** At $e^L = e^T = \frac{59}{10}$ ($\cosh L = \frac{3581}{1180} > 3$), exact integer proof certifies $\sin^2\theta = \frac{1392400}{14215961} > \frac{3-\sqrt{5}}{8} = \sin^2(\pi/10) \implies 20\theta > 2\pi$, with pure-$\mathbb{Q}$ interval certification of ALL Section 5 & Section 6 length, cone-filling, and tree-walk margins ($\varepsilon > 0.45$, $D_c > 0.60$, $2T/\min(\varepsilon, D_c) < 8 < 20$).
3. **$>10^{929}$-Fold Parameter Compression of Section 4.1 (`Eq. 4.1`):**
   - Slashes $(g=100, d=103, c=2060^{-103}, r=100c^{-1}, Q_0 = 320{,}000\cdot 2060^{309} \text{ [1,030 digits]})$ down to $(s_{\max}=9 \text{ [girth } \ge 20\text{]}, d=20, c=41^{-20}, r=11c^{-1}, Q_0 = 3{,}872\cdot 41^{60} \text{ [101 digits]})$, preserving all four Main Theorems A–D of `arXiv:2611.36189v1` with a certified **$>10^{929}\times$ reduction**!
4. **Verification:**
   - **Python zero-float verifier:** `verify_kourovka_compression.py` -> `OVERALL: ALL PASS` (SHA-256 `b7660576f4903bca`).
   - **Zero-dependency Lean 4.36.0 kernel:** `KourovkaRankCompression.lean` -> `EXIT 0` (`-DwarningAsError=true`, 8/8 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, 4 zero-axiom theorems).

---

## 2. Bridges & Non-Overlap

- **Bridges to `lluiseriksson/*`:** `hyperbolic-spectral-gap-geometry`, `spectral-graph-extremal-geometry`, `coding-discrete-information-geometry`.
- **Zero Overlap:** Completely disjoint from `pc-main` Erdős #86 (`HypercubeC4`), `lenovo-ym` 4D Yang-Mills, `ym-weak-rg-architect` (`OPP-29`), `lenovo-overflow` (`OV-2..OV-4`), and MSI `F26–F27`. Ready for `lenovo-overflow` or `pc-principal` paper drafting!
