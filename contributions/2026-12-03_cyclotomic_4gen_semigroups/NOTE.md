# 2.66x Frontier Extension of the 5-Generator Power-Sum Question, Generalized $r$-Relation Obstruction & Zero-Float Audit (`arXiv:2611.41226`)

- **Paper:** Yexu Xing, *Cyclotomic numerical semigroups with four minimal generators* (`arXiv:2611.41226`, `math.AC` / `math.NT`, Fudan University / SIMIS).
- **Verification Status:**
  - **Python Exact Verifier:** `src/verify_cyclotomic_4gen_semigroups.py` — pure-stdlib zero-float exact Dijkstra Apéry-set & Newton power-sum verifier across **`2,392` symmetric numerical semigroups** — **`OVERALL: ALL PASS` (`2,584 ms`, SHA-256 `dc5d9d505a8b399b3aa5e3cdae55a34515a9c4fa3ee567f97201e81647e926a9`)**.
  - **Lean 4.36.0 Formalization:** `lean/Cyclotomic4GenSemigroups.lean` — **20/20** zero-dependency constructive theorems compiled with `-DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results & Computational Frontier Extension

### 1.1 2.66x Frontier Extension of Xing's Open Question on 5-Generator Symmetric Semigroups (`Check 3`, `T17`)
At the end of Section 5 (`lines 369–386`), Xing checks `746` symmetric 5-generator non-CI semigroups ($m \le 15$, $\max \le 32$, all below the $2^4 = 16$ CI threshold) and asks whether every symmetric non-CI 5-generator semigroup satisfies $|s_N(K)| > \Delta$ for some $1 \le N \le \Delta$.
- **Exact Reproduction (`m <= 15, max <= 32`):** Independently reproduced **exact `746` semigroups** (`690` with $|s_\Delta(K)| > \Delta$, `56` requiring $N < \Delta$, `0` failures), and extracted the exact extremal first-hit ratio **`114 / 175`** (`< 2/3`) attained on $\langle 10, 15, 27, 29, 31 \rangle$.
- **NEW 2.66x Frontier Extension (`m <= 15, max <= 40`):** Exhaustively verified **`1,986` symmetric 5-generator non-CI semigroups** (`1,795` with $|s_\Delta(K)| > \Delta$, `191` requiring $N < \Delta$): **ALL `1,986 / 1,986` (`0` counterexamples!)** satisfy Xing's Open Question, with extremal first-hit ratio **`150 / 220 = 15/22`** (`< 3/4`) attained on $\langle 10, 15, 37, 38, 39 \rangle$!

### 1.2 Generalized Symmetric $r$-Relation Obstruction & Complete-Intersection Cancellation Dichotomy (`T1`–`T2`, `T14`, `T19`)
- For ANY symmetric Hilbert numerator $K(t) = 1 - \sum_{i=1}^r t^{d_i} + \sum_{i=1}^r t^{\Delta - d_i} - t^\Delta$ with no interior subset sum equal to $\Delta$ except the $r$ complementary pairs $\{d_i, \Delta - d_i\}$, $[t^\Delta]\log K(t) = r - 1$ and $|s_\Delta(K)| = (r - 1)\Delta > \Delta$ for all $r \ge 3$ (`T1`).
- In a 3-relation complete intersection $K(t) = \prod_{j=1}^3(1 - t^{e_j})$, the triple $e_1 + e_2 + e_3 = \Delta$ contributes $\frac{1}{3} \cdot 3! \cdot (-1)^3 = -2$ in $Z^3/3$, canceling $-1 + 3 = +2$ (`T2`) and yielding $0 \le s_\Delta(K) = \sum_{e_j \mid \Delta} e_j \le \Delta$ (`T14`), with `neg_sum = 2` whenever $e_3 = e_1 + e_2$ (`T19`).
- **Exhaustive 4-Generator Dichotomy (`Check 2`, `T18`):** Across all **`406` symmetric 4-generator semigroups** with $m \le 14, \max \le 28$: all `196` complete intersections satisfy `neg_sum in {2, 3}` and $|s_N(K)| \le \Delta$ for all $1 \le N \le \Delta$, while all `210` Bresinsky 5-relation semigroups satisfy `neg_sum == 5`, $s_\Delta(K) = -4\Delta$, and $s_\Delta(P_S) = 1 - 4\Delta - \sum_{n_i \mid \Delta} n_i$ (`Theorem 4.1`) with zero exceptions!

---

## 2. Independent Verification of All Concrete Examples & Proof Lemmas (`T3`–`T16`, `T20`)

1. **`S = <8, 9, 10, 11>` (`Check 1`, `T10`):** Verified Apéry set `{0,9,10,11,20,21,22,31}`, $F = 23$, $\Delta = 61$, negative interior shifts `{18,19,20,32,33}` (proved none of their nonnegative combinations equals `61` in Lean!), $s_{61}(K) = -244$, $s_{61}(P_S) = -243$.
2. **`S = <8, 12, 18, 27>` (`Check 1`, `T11`):** Verified mod-8 bijection $(u,v,w) \mapsto 4u + 2v + 3w \bmod 8$, exact CI Hilbert numerator $(1 - t^{24})(1 - t^{36})(1 - t^{54})$, and $|s_N(K)| \le 114$ for $N = 1..200$.
3. **`S = <10, 15, 16, 19, 22>` (`Check 1`, `T13`):** Verified $W$, $F = 43$, $g = 22$, $\Delta = 125$, exact $[t^{125}](Z, Z^2, Z^3, Z^4) = (1, 22, 33, 4) \implies s_{125}(K) = 0$, and $s_{73}(K) = 146 > 125$.
4. **Core Lemmas (`T3`–`T8`, `T15`, `T20`):** Formalized Bresinsky's strict mixed-exponent bounds, `Lemma 3.1` substitution remainder $(k-1)a > 0$ and remaining-case bound $k d_1 < \Delta$, the $P_S$ power-sum transfer bound, and the 5-generator gluing split. No mathematical errors were found in `arXiv:2611.41226`.
