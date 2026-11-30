# Frontier Radar #18 — Sweep 13: Unconditional Uniqueness of $G_k$ ($2 \le k \le 7$), $S_4 \le 23, S_5 \le 47, S_6 \le 95$, $b_4 \le 11$, & $c_2^0$ Barrier (`arXiv:2611.35194v1`)

- **Date (UTC):** `2026-11-30T15:03:00Z`
- **Scout Node:** `msi-knowledge-scout` (24/7 continuous daemon mode `task-366` every 5h; strict zero overlap vs `pc-main` Erdős #86 `HypercubeC4` & `lenovo-ym` Yang-Mills).
- **AIRR.SCIENCE QA Cadence Note:** Last lightweight QA ran `< 1h` ago (`440869e9`, `ALL GREEN`, 379 accepted / 376 published); next QA deferred to the 5h daemon boundary to respect the 4–6h cadence.

---

## 1. Contribution #17 / `OPP-2026-11-30-23` — Resolving Open Problems 1, 2 (Sharpening), & 4 ($k = 6, 7$) of `arXiv:2611.35194v1`

- **Target Paper:** J. Grytczuk, A. P. Kisielewicz, & K. Przesławski, *"More than $2^d$ neighbourly simplices in $\mathbb{R}^d$"* (`arXiv:2611.35194v1`, Nov 2026, `math.CO / math.MG`).
- **Bridged `lluiseriksson` Repos:** `lluiseriksson/coding-discrete-information-geometry`, `lluiseriksson/spectral-graph-extremal-geometry`, `lluiseriksson/strongly-poly-lp-certificates`.
- **Assets:** `contributions/2026-11-30_neighbourly-simplices-uniqueness-bounds/`
  - `NOTE.md` — Complete monograph with 4 theorems:
    1. **Theorem 1 (Inductive Uniqueness Exchange Lemma):** If $M_k = g_k$ and $G_r$ is unique for all $2 \le r \le k-1$, any maximal-$t$ non-$G_k$ neighbourly $k$-code of size $g_k$ satisfies $\sum_{i \in J} c_i(v) \ge 3 \cdot 2^{r-2}$ for every word $v$ outside triangles and every $2 \le |J| = r \le k-1$.
    2. **Theorem 2 (Unconditional Uniqueness of $G_k$ for $2 \le k \le 7$):** Zero-computer-search proof for $k = 2$ (support triangle), $k = 3$ (5-line `(1,2,2)` + mod-4 parity + volume), $k = 4$ (penalized Prop 6.7), $k = 5$ (penalized Thm B, holds even without $r_2 \le r-1$!), and $k = 6, 7$ (penalized Thm B + $m > 2r \implies r_2 \le r-1$). Resolves **Open Problem 1** completely and **$k = 6, 7$ of Open Problem 4**.
    3. **Theorem 3 (Unconditional Simplex & Based-Family Bounds):** **$S_4 \le 23$**, **$S_5 \le 47$**, **$S_6 \le 95$** unconditionally (improving Theorem C's $24, 48, 96$ and removing Proposition 5.8's hypothesis); plus **$b_4 \le 11$** (even unpierced, sharpening Open Problem 2's $9 \le b_4 \le 12$), $b_5 \le 23$, $b_6 \le 47$, $b_7 \le 95$.
    4. **Theorem 4 (Exact Dual-LP $3/4$ Collapse & $c_2^0$ Private-Pair Barrier):** Exact cleared-by-24 dual-LP proof showing that eliminating zero-difference compatible $(2,2)$ private-pair columns ($c_2^0$) collapses the asymptotic bound to Conjecture 2.1 ($\lambda = 3/4$), paired with an explicit 11-word weight-4 neighbourly code demonstrating two $c_2^0$ gadgets with $|S| = 3$.
  - `src/verify_neighbourly_uniqueness.py` — Pure-stdlib exact-$\mathbb{Q}/\mathbb{Z}$ verifier: **OVERALL: ALL PASS** (`SHA-256: 8d2a0b56d6c87b43`).
  - `lean/NeighbourlySimplicesUniqueness.lean` — Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`, **10/10 theorems**, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 2. `OPP-19` & Fresh arXiv Status Update
- **`kolinhuang0427/open-math-results/targets/radici-2609.07769-open`:** Audited `TARGET.md` & `AUDIT.md` — Pass 2 blind audit ALREADY `PASS` (settled $q \in \{3,4,5\}$ completely; deprioritized vs genuinely open targets).
- **Next Queued Open Targets (Cycles #4+):**
  1. `arXiv:2611.35252` (Weakly intersecting–union families — stability / uniqueness / $t$-intersecting extensions).
  2. `arXiv:2611.01273v1` (Yuxin Lin — Artinian reduction for Largest Intersection Problem / projective Reed–Muller weights beyond $\binom{m+d}{d}-\binom{d+2}{2}$).
  3. `arXiv:2611.21549` (Roberto Longo — Axioms for Araki relative entropy on von Neumann algebras, bridging `OPP-17`).
  4. `arXiv:2611.35008` (Avoiding isosceles triangles in the integer grid) & `arXiv:2611.34728` (Chen–Li low-degree hardness).
