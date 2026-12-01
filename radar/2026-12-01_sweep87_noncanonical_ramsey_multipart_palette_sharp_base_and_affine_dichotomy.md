# Frontier Radar #87 — Ramsey Sets Which Are Not Canonically Ramsey (`arXiv:2611.41764`)

- **Date:** 2026-12-01
- **Source:** [`arXiv:2611.41764`](https://arxiv.org/abs/2611.41764) (Ayush Basu, Eion Mulrenin, Christian Reiher, Vojtěch Rödl, Marcelo Sales, & Mathias Schacht, *"Ramsey sets which are not canonically Ramsey"*)
- **Contribution Built:** [`contributions/2026-12-01_noncanonical-ramsey-multipart-palette-sharp-base-and-affine-dichotomy/NOTE.md`](../contributions/2026-12-01_noncanonical-ramsey-multipart-palette-sharp-base-and-affine-dichotomy/NOTE.md) (**Contribution #100**, `OPP-2026-12-01-108`)
- **Domain:** Ramsey Theory / Canonical Ramsey Theory / Combinatorial Number Theory
- **Anti-Overlap Status:** Zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang–Mills (`lenovo-ym`), or Sweeps #1–#86.

---

## Core Findings & Four Unconditional Theorems

1. **Exact Minimum Palette Threshold $c^*(r, m) = r(m - 1) + 1$ for Arbitrary $m$-Part Patterns:**
   - **Bucket-Collapse Lower Bound:** No hypergraph with $\chi(\mathcal{H}) > r$ admits a $c$-coloring with $c \le r(m-1)$ giving every edge $\ge m$ distinct colors.
   - **Matching Upper Bound:** Upgrading `Theorem 2.4` and `Theorem 4.4` to $C = r(m-1) + 1$ partition classes and $\binom{C}{m}$ base copies realizes ANY prescribed $m$-part pattern ($2 \le m \le e(F)$ or $k$) with $r$-Ramseyness and girth $> g$ using **EXACTLY $r(m-1) + 1$ colors** (recovering $r + 1$ at $m = 2$, and exact rainbow witness threshold $r(k-1) + 1$ at $m = k$).
2. **Exact Dimension-Independent Sharp Base Threshold $T^*(k, n) = 2k - 1$ ($\Omega(n^n)$ Compression of `Section 5`):**
   - Slashes `arXiv:2611.41764`'s base $T = 2kn + 1$ in the Hales–Jewett $\to \mathrm{AP}_k$ embedding to $T \ge 2k - 1$ for **ALL** $n \ge 1$ via the exact geometric series bound $2(k-1)\frac{T^{\nu-1}-1}{T-1} \le T^{\nu-1}-1 < T^{\nu-1}$.
   - Proves exact unimprovability at $T = 2k - 2$: for ALL $k \ge 3, n \ge 2$, the explicit word sequence $\vec{y}_a = (1 \text{ if } a \text{ odd else } k,\, \lfloor(a+1)/2\rfloor, 1, \dots, 1) \in [k]^n$ maps to an exact $k$-term AP ($d = k - 1$) that is **never** a quasiline.
3. **Complete Ordered-Graph 2-Partition Canonicality & Diamond Gluing Obstruction:**
   - Proves $N_{\mathrm{can}}^{(2)}(F) \le 1$ for ALL 2-connected ordered graphs on $n \ge 5$, and $N_{\mathrm{can}}^{(2)}(F) = 2 \iff F \in \{K_3,\, C_4[\{1,2\},\{3,4\}]\}$ across ALL 2-connected ordered graphs (leaving $\ge 2^{e-1}-3 \ge 1$ non-canonical 2-partitions on every $(e,v)$-inseparable $F$, with equality $1$ uniquely for $K_3$).
   - Exhibits the exact 6-vertex diamond ($K_4 - e$) 2-copy forest gluing creating an induced ordered 3-color parasitic copy $\{0,2,3,5\}$, proving $(e,v)$-inseparability cannot be relaxed to 2-connectivity in forest-based constructions.
4. **Exact `DGPV` Affine-Dependence Dichotomy for Gallai–Witt (`Theorem 1.3`) & Exact Hypercube Count:**
   - Proves a 2-partition $X = X_1 \dcup X_2 \subseteq \mathbb{Z}^d$ is `DGPV`-canonical $\iff X_1, X_2$ lie on two parallel hyperplanes; consequently, **100% of all partitions of any affinely independent $X$** — including the 2D corner $\{(0,0),(1,0),(0,1)\}$ highlighted on line 543! — are `DGPV`-canonical, whereas every affinely dependent $X$ has non-canonical circuit-singleton 2-partitions $\{X \setminus \{z\}, \{z\}\}$.
   - Proves $\{0,1\}^d$ has **EXACTLY $d$** `DGPV`-canonical and **$2^{2^d-1} - 1 - d$** non-canonical unordered 2-partitions for every $d \ge 1$ ($d=4$: $4$ vs $32{,}763$).

## Verification

- **Python Exact $\mathbb{Z}/\mathbb{Q}$:** `verify_noncanonical_ramsey_sharp.py` — `OVERALL: ALL PASS`, SHA-256 `4aea957073854ad64976165263ab2a5002ff3d386df53584a821b4e0df19e7ae`.
- **Lean 4.36.0:** `NoncanonicalRamseySharp.lean` — `10/10` theorems, `-DwarningAsError=true`, `EXIT 0` (`2.21s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2` literally 0-axiom, `8` `[propext, Quot.sound]`).
