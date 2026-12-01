# Frontier Radar #91 — Finite-Order Independence: Stability, Lifting, and Strong Convergence (`arXiv:2611.41877`)

- **Date:** 2026-12-01
- **Source:** [`arXiv:2611.41877`](https://arxiv.org/abs/2611.41877) (Ethan Davis, Caltech, *"Finite-order independence: stability, lifting, and strong convergence"*)
- **Contribution Built:** [`contributions/2026-12-01_finite-order-independence-edge-ball-sqrt2-transport-and-gauss-chebyshev/NOTE.md`](../contributions/2026-12-01_finite-order-independence-edge-ball-sqrt2-transport-and-gauss-chebyshev/NOTE.md) (**Contribution #104**, `OPP-2026-12-01-112`)
- **Domain:** Operator Algebras / Free Probability / Von Neumann Algebras
- **Anti-Overlap Status:** Zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang–Mills (`lenovo-ym`), or Sweeps #1–#90.

---

## Core Findings & Four Unconditional Theorems

1. **Sharp Edge-Centered Ball Ceiling on $\mathbb{F}_s \to U(N)$ & Multi-Generator Ceiling:**
   - For odd exact-character radius $R = 2r + 1$, the edge-centered ball $E_r = B_r \cup \{g : |g|=r+1, g_1 = a\}$ is orthonormal in $L^2(M_N(\mathbb{C}), \operatorname{tr}_N)$ with exact size $|E_r| = \frac{(2s-1)^{r+1}-1}{s-1} \le N^2$, strictly beating `Proposition prop:exact-character-radius-ceiling`'s vertex ball $|B_r|$ (ruling out $R=5$ in $U(5)$ [$17 \le 25 < 26$], $R=7$ in $U(8)$ [$53 \le 64 < 80$], and $R=3$ for $\mathbb{F}_3$ in $U(3)$ [$7 \le 9 < 12$]).
   - Upgrades `prop:relative-degree-ceiling` to $M = \sum_{i=1}^s m_i$ generators: $\sum_{j=0}^r M^j \le n^2$ ($L \le \frac{4\log n}{\log M} + 1$).
2. **Exact Optimal Constant $\sqrt{2}$ in `Lemma lem:equal-trace-unitary-transport`:**
   - One-line spectral proof $2\tau(1 - |a|) \le \frac{2}{1+\sqrt{1-\|P-Q\|_\infty^2}}\|P-Q\|_2^2 \le 2\|P-Q\|_2^2$ slashes Davis's constant `2` to the **unimprovable constant $\sqrt{2}$** (sharp at every orthogonal pair $P \perp Q$, approaching $1$ as $\|P-Q\|_\infty \to 0$).
3. **Exact Free-Semicircular Commutator Moments & Spectral Chord Tightening:**
   - Exact `NC_2(4m)` counts evaluate $\tau((i[S,T])^{2m}) = 2, 10, 66$ ($m = 1, 2, 3$; $\kappa_2 = \kappa_4 = \kappa_6 = 2$), giving the exact rational dual-norm bracket $\frac{4}{5} \le \tau(|i[S,T]|)^2 \le 2$ for `Corollary cor:optcost-polynomial-cost`, while $\|[w, A]\|_2 \le 2\rho\sqrt{1-\rho^2/4}\|A\|_2$ tightens `prop:gue-motion-obstruction`.
4. **Complete Gauss–Chebyshev Classification in $M_2(\mathbb{C})^{\oplus K}$ & Exact $w \in [\frac{1}{3}, \frac{2}{3}]$ Phase Diagram:**
   - Proves $n$-independence of rank-$(1,\dots,1)$ projections in $M_2(\mathbb{C})^{\oplus K}$ is exact $K$-point quadrature for the arcsine measure: **$2K$-independence is impossible for ALL positive central weights** ($\int q^2 d\mu_{\mathrm{arcsine}} \ge 2^{1-2K} > 0$), while **$(2K-1)$-independence is attained uniquely** at uniform Gauss–Chebyshev nodes (exact **3-independence** in $M_2 \oplus M_2$ at $w=\frac{1}{2}$ in $\mathbb{Q}(\sqrt{2})$; exact **5-independence** in $M_2^{\oplus 3}$ at $w=\frac{1}{3}$ in $\mathbb{Q}(\sqrt{3})$).
   - Pinpoints `prop:order-two-arbitrary-obstruction` at the exact sharp boundary $w = \frac{1}{3}$ of the 2-independence feasibility window $w \in [\frac{1}{3}, \frac{2}{3}]$.

## Verification

- **Python Exact $\mathbb{Z}/\mathbb{Q}/\mathbb{Q}(\sqrt{2})/\mathbb{Q}(\sqrt{3})$:** `verify_finite_order_independence_sharp.py` — `OVERALL: ALL PASS`, SHA-256 `3eb8e116952455198c3d55ec7e689379d90faa5ac3f61080c98492255b5d2492`.
- **Lean 4.36.0:** `FiniteOrderIndependenceSharp.lean` — `10/10` theorems, `-DwarningAsError=true`, `EXIT 0` (`1.69s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`4` literally 0-axiom, `6` `[propext, Quot.sound]`).
