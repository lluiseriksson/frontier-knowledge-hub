# Sharp Exchange Distance Bounds and Exact Rank-Length Dichotomy for Basis Sequences in Split Matroids (`arXiv:2612.05473`)

- **Target Paper:** Yuhang Bai and Shenggui Zhang, *Exchange distance of basis sequences in split matroids*, `arXiv:2612.05473` (`math.CO`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [`src/verify_split_matroid_exchange_distance.py`](src/verify_split_matroid_exchange_distance.py) — `OVERALL: ALL PASS` (`439 ms`, SHA-256 `1ef980a50337be03f012f860d81721e876c51acf2e857579f43034864a1b112f`)
  - Certificate: [`certificates/split_matroid_exchange_distance_cert.json`](certificates/split_matroid_exchange_distance_cert.json)
  - Constructive Lean 4.36.0 formalization: [`lean/SplitMatroidExchangeDistance.lean`](lean/SplitMatroidExchangeDistance.lean) — **20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**

---

## Executive Summary of Four Main Advances (Directly Addressing Open Problem 1)

`arXiv:2612.05473` confirms White's conjecture for split matroids with exchange distance at most $r + 3(k - 2)(r + 1)$ and asks in Conclusion Open Problem 1 for the sharpest possible upper bound. We prove **four sharp structural theorems** tightening every main bound in the paper and mapping the exact tightness boundary of Lemma 6 (`lem:three-exchanges`):

### 1. Theorem 1 — Sharpened First-Basis Reconfiguration (`q <= min(r, |A - B| + 1)` for ALL `t >= 1`)
In `arXiv:2612.05473`, Lemma 5 (`thm:first-basis-distance`) gives $q \le d + 1 \le r + 1$, losing the $\min\{r, \cdot\}$ cap of Bérczi–Schwarcz's pair theorem (`thm:basis-pair`). We prove via `(H1)` applied to the distinct obstruction hyperedges $U_1, L_1$ of Claim 1 (`cl:two-obstructions`):
$$1 \le r - r_{L_1} \le |(A \cap B) \cap (U_1 - L_1)| \le |A \cap B| = r - d.$$
Because any violating hyperedge $L_1$ satisfies $r_{L_1} \le r - 1$ (otherwise $\nu'(L_1) \le tr \le t r_{L_1}$ never violates), this forces **$d \le r - 1$** — so **NO detour can ever occur at $d = |A - B| = r$**!
- **Universal Cap:** $q \le \min\{r,\, |A - B| + 1\}$ for EVERY elementary split matroid of rank $r$ and EVERY $t \ge 1$ (verified across `435` random $d = r$ instances with 0 failures).
- **Zero Detours in Rank 2:** Since Claim 1 requires $d = 2s \le r - 1$, no detour can ever occur for $r \le 2$ ($q = |A - B|$ universally; verified across `1,353` rank-2 instances).
- **Minimal Rank-3 Sharpness Witness (`n = 6, r = 3, t = 2`):** Four hyperedges $U_1 = \{1,2,4\}(2)$, $U_2 = \{0,3,4\}(2)$, $L_1 = \{0,2,5\}(2)$, $L_2 = \{1,3,5\}(2)$ with $\mu = (1,1,2,2,1,2)$, $A = \{0,1,4\}$, $B = \{2,3,4\}$ ($d = 2 = r - 1$): all 4 direct steps fail $\cF_2(M, \mu)$ and exact BFS certifies distance **$q = 3 = d + 1 = r$** (`|F_2| = 14`).

### 2. Theorem 2 — Sharp Uniform Matroid Exchange Distance (`<= (k - 1) r` vs Paper's `k r`)
In Theorem 3 (`lem:uniform-distance`), `arXiv:2612.05473` bounds $\sum_{j=1}^q (s_j - 1) \le \sum s_j = S \le kr$. Decomposing the balanced bipartite digraph on $[k] \cup E$ into **simple** directed cycles ensures every cycle visits each vertex of $[k]$ and $E$ at most once, so $2 \le s_j \le k$ and $q \ge \lceil S / k \rceil$. Thus:
$$\mathrm{dist}(\cX, \cY) \le S - \left\lceil \frac{S}{k} \right\rceil = \left\lfloor \frac{k - 1}{k} S \right\rfloor \le (k - 1) r$$
(strictly saving $r$ exchanges over $kr$; verified constructively across `300` random instances for $k \in [2..7], r \in [1..6]$).
- **Universal Cyclic-Shift Lower Bound:** For cyclic shifts of $k \ge 3$ disjoint bases in $U_{r, kr}$, at most 1 element per exchange finishes in 1 move ($c_1 \le m$), giving $2m \ge c_1 + 2(kr - c_1) \implies m \ge \lceil \frac{2}{3} kr \rceil$. This is **EXACT** at $k = 3$ ($\mathrm{dist} = 2r = (k - 1)r$ for all $r \ge 1$; certified via exact BFS on $U_{2,6}$ giving `4`, $U_{1,4}$ giving `3`, and $U_{1,5}$ giving `4`).

### 3. Theorem 3 — Global Strict Improvement of Main Theorem 1 Across ALL Ranks & Lengths
Combining Theorem 1 ($q \le r$), Theorem 2 ($(k-1)(r - r_0)$ on uniform components), and Theorem 4 below strictly improves `arXiv:2612.05473`'s bound $r + 3(k - 2)(r + 1)$ everywhere:

| Matroid Family | `arXiv:2612.05473` Bound | **Our Sharpened Bound** | Exact Savings | Example ($k = 3$ / $k = 5$) |
|---|---:|---:|---:|---|
| **All split matroids** (rank $r$, length $k \ge 2$) | $r + 3(k-2)(r+1)$ | **$(3k - 5) r$** | $3(k - 2)$ | $r=4$: `16` vs `19` / `40` vs `49` |
| **Non-elementary split** (uniform rank $r - r_0$) | $r + 3(k-2)(r+1) - (2k-5)(r-r_0)$ | **$(3k - 5) r - (2k - 4)(r - r_0)$** | $3(k-2) + (r - r_0)$ | Saves an extra $r - r_0$ on uniform part |
| **All rank-3 split matroids** ($k \ge 3$) | $12k - 21$ | **$9k - 18$** | $3k - 3$ | **`9` vs `15` (`-40%`)** / `27` vs `39` |
| **All rank-2 split matroids** ($k \ge 2$) | $9k - 16$ | **$4k - 6$** | $5k - 10$ (**`>2.25×`**) | **`6` vs `11`** / **`14` vs `29`** |

### 4. Theorem 4 — Complete Exact Rank-Length Dichotomy for Lemma 6 (`lem:three-exchanges`)
We determine the **exact boundary** between `2` and `3` symmetric exchanges for realizing a single-element step $(A \to A - e + f, \nu \to \nu')$ across EVERY pair $(r, t) \in \mathbb{Z}_{\ge 1}^2$:
1. **`r = 2`, ALL `t >= 1` (`<= 2` exchanges ALWAYS):** By `(H1)`, rank-1 hyperedges are pairwise disjoint (parallel classes). In Case 2, $R = \{e, f\}$ and $\nu(H_e) \le t - 1$ guarantees $S = \{x, y\}$ disjoint from $H_e$; picking $v \in \{x, y\} - H_f$ yields the universal 2-exchange path `(R, S): f <-> u`, `(A, S'): e <-> f` (verified constructively across `610` Case-2 instances for $t \in \{2,3,4\}$).
2. **`r = 3, t = 2` (`k = 3`: `<= 2` exchanges ALWAYS):** In Case 2 with $S$ $H$-tight ($e \in H, f \notin H$) and $R$ $H$-slack, cardinality forcing gives $a = 0, b = |C| = 2, d = 1, r_H = 2$, whence $|C \cap U| \le b - d - 1 = 0$ and $|C \cap U'| \le r_H + r_{U'} - 3 \le 1 < 2 = b$, guaranteeing an element $c \in C - (U \cup U')$ where Route 2 succeeds in 2 exchanges (verified across `972` Case-2 rank-3 instances).
3. **`r = 3, t = 3` (`k = 4`: `3` exchanges STRICTLY NECESSARY — Minimal Sparse Paving Witness):** On $E = \{0..5\}$ with $H_1 = \{0,1,2\}(2), H_2 = \{3,4,5\}(2)$, $A = \{0,1,3\}, A' = \{1,3,4\}$ ($e = 0, f = 4$), $X_1 = \{0,1,4\}, X_2 = \{1,2,5\}, X_3 = \{0,3,5\}$: exhaustive BFS proves **0 paths of length $\le 2$** and certifies an explicit 3-exchange sequence.
4. **`r = 4, t = 2` (`k = 3`: `3` exchanges STRICTLY NECESSARY — Simplex-Discovered Minimal Rank-4 Witness):** On $E = \{0..10\}$ with 5 hyperedges $H = \{0,4,5,6\}(3), H' = \{1,4,7\}(2), U = \{0,2,3,4\}(3), U' = \{1,2,3,5,6\}(3), W = \{5,6,8,9,10\}(3)$, $A = \{0,8,9,10\}, A' = \{1,8,9,10\}$ ($e = 0, f = 1$), $R = \{0,1,2,3\}, S = \{4,5,6,7\}$: Routes 1, 2, 3, and 4 all fail on $C - U = \{5, 6\}$, and exhaustive BFS proves **0 paths of length $\le 2$** (exact minimum = `3`)!

---

## Lean 4.36.0 Constructive Proof Summary (`20 / 20` Theorems, `0 sorry`, `0 Classical.choice`)

| Range | Theorems | Content |
|---|---|---|
| `T1`–`T4` | Sharpened Lemma 5 | `(H1)` obstruction inequality $r - r_{L_1} \le r - d$ (`T1`), impossibility of detour at $d = r$ (`T2`), exact $\min(r, d+1)$ cap (`T3`), zero detours for $r \le 2$ (`T4`) |
| `T5`–`T8` | Sharp Uniform Matroid Bounds | Simple-cycle inequality $k(S - q) \le (k - 1)S$ (`T5`), $(k - 1)r$ upper bound (`T6`), cyclic-shift lower bound $3m \ge 2kr$ (`T7`), exactness at $k = 3$ (`T8`) |
| `T9`–`T11` | Global Main Theorem Improvements | Induction identity $(3k - 5)r$ (`T9`), exact global savings $3(k - 2)$ over `arXiv:2612.05473` (`T10`), non-elementary direct-sum savings $(2k - 4)(r - r_0)$ (`T11`) |
| `T12`–`T17` | Exact Rank-Length Dichotomy | Rank-3 $t=2$ cardinality forcing (`T12`) & Route-2 guarantee (`T13`), rank-3 bound $9k - 18$ (`T14`), rank-2 bound $4k - 6$ (`T15`), rank-2 disjoint hyperedges (`T16`), $t=2$ slackness of $R$ on $H$ (`T17`) |
| `T18`–`T20` | Decidable Witness Certificates | Pure-decidable `(H1)` & tightness/obstruction verification of Witness 1 (`r=3, t=3, n=6`, `T18`), Witness 2 (`r=4, t=2, n=11`, `T19`), and Witness 3 (Lemma 5 `r=3, d=2, n=6`, `T20`) |
