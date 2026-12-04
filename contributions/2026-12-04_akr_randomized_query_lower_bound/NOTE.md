# Audit & Verification Note — arXiv:2612.06110

**Title:** An $\Omega(n^{7/5})$ Randomized Query Lower Bound for Monotone Graph Properties  
**Author:** Xiaoming Sun (Institute of Computing Technology, Chinese Academy of Sciences; UCAS)  
**arXiv ID:** `arXiv:2612.06110` (`cs.CC` / `math.CO`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #313 (Sweep `#4687`, Contrib `#4585`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — line-by-line audit of `main.tex` (lines 1–827) confirms the entire $\Omega(n^{7/5})$ bounded-error randomized query lower bound for nontrivial monotone graph properties (improving Hajnal's $\Omega(n^{4/3})$ for $R_{1/3}(f)$ and Chakrabarti–Khot's $\Omega(n^{4/3}(\log n)^{1/3})$ for $R_0(f)$).

Key proof stages & technical checks verified from source:
1. **Bounded-Error Coupling & Potential-Based Minterm Degree Bound (`Lemmas 3–4`):**
   - Coupling at minterm boundaries yields $|P| \le 3t$.
   - Constructing $Y_u$ on $k$ selected rows ($k = 1 + \lfloor r/4 \rfloor$) and $L = \lfloor(\Delta - 2d_0)/(2d_0 + 1)\rfloor$ disjoint groups inside $N_0 \setminus K_i$, the potential $\sum_i (r+1)^{\deg(i)}$ strictly decreases even if unselected rows hold degree $\Delta$: unselected rows keep identical degrees while the $k$ selected rows contribute $\le k(r+1)^{\Delta-1} < (r+1)^\Delta$, strictly less than $x_0$ alone in $P$. Involution counting gives $kL \le 6t$, hence $\Delta \le 2d_0 + (24y+1)(2d_0+1) \le 600(1+y)^2$.
2. **Checkerboard Obstruction & Propagation (`Lemmas 5–8`):**
   - `Lemma 5` nonpacking forces $a\lambda \le 3t$ and $(r-a+1)(s-\lambda+1) \le 3t$.
   - Step-descent on free column counts (`Lemma 6`, step $\eta = \lceil 6T/r\rceil + 2 = O(x)$) rules out positive sub-half inputs ($n = O(x^2) \implies \text{contradiction}$ for $t \le n^{7/5}$).
   - Aligning $a_0$ top rows and pairing 1 min-degree long column of $P$ with 1 min-degree short column of $Z$ confines any possible conflict to a single column on $r - a_0$ bottom rows, propagating rejected checkerboards $M(a_0, b)$ downward to $L = \lceil 32T/\min\{r,s\}\rceil + 4$.
3. **Corner Witness Extraction (`Lemma 9`, `sec:corner`):**
   - At first negative step $D(w, j) \to D(w+\eta, j+1)$, shifting $\eta \ge |S|$ columns/rows via $(\eta - |S|)$ unused rows in $U'$ and $(\eta + |S|)$ unused rows in $V'$ preserves `old <= new` everywhere except inside $E = Q \cap (S \times (C \setminus \{c\}))$, isolating a $O(x)$-row, $O(x^2)$-degree witness $E$ inside a row/column-symmetric free rectangle $U' \times (C \setminus \{c\})$.
4. **Packing Obstruction & Split Reduction to Simple Graphs (`Lemmas 10–11`, `Theorems 1–2`):**
   - `Lemma 10`: Subset packing requires $1 \le \ell \binom{d}{k}(a/p')^k \le \ell (eda/(kp'))^k$ with $k = \lceil (q-\ell+1)/b \rceil \ge \Omega(n^{1/5})$. Taking $k$-th roots and multiplying by $b$ yields $\Omega(n^2) \le p'(q-\ell+1) \le 2e \cdot abd = O(x^5)$, forcing $x = \Omega(n^{2/5})$, i.e., $t = \Omega(n^{7/5})$ (cleared integer exponent $n^7 \le C t^5$).
   - `Lemma 11` (bounded-error Gröger split reduction): Vertex-support tradeoff $J(p,m)$ forces either $k^3 < 4B_*^2$ or $k^3 \le k^4 < 16B_*^2$ ($B_* = 3t = \Omega(n^{3/2})$), lifting the bipartite bound to all nontrivial monotone properties of $n$-vertex simple graphs via balanced clique/independent-set bipartition.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_akr_randomized_query_lower_bound.py`):**
   - Pure stdlib `int` & `fractions.Fraction`.
   - Exhaustively simulates the `Lemma 9` $3 \times 3$ block-comparison matrix on concrete dimensions, verifying `old <= new` outside $S \times (C \setminus \{c\})$ and row/column symmetry of the background on $U' \times (C \setminus \{c\})$.
   - Verifies `Lemma 4` potential drop and quadratic bound $(2d_0 + (L+1)(2d_0+1)) \le 600(1+y)^2$ over rational $(r, t)$ sweeps.
   - Verifies `Lemma 8` checkerboard propagation bound, `Lemma 10` exact combinatorics $\binom{d}{k} \le (ed/k)^k$ via rational Taylor upper bound on $e = \exp(1)$, and `Lemma 11` Case 1 & 2 $k^3 < 16 B_*^2$ bounds.
   - Emits `certificates/akr_randomized_query_lower_bound_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/AkrRandomizedQueryLowerBound.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
