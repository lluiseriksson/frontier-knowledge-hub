# Complete Refutation of Udrea Păun's Conjecture 2.13 ("More Extended Černý Conjecture") and Exact Closed-Form Resolution of Problems 1.23–1.24

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Reference:** Udrea Păun, *$G^+$ Method and Černý Conjecture* (`arXiv:2611.41266`, 30 November 2026).

---

## 1. Executive Summary & Exact Refutation

In `arXiv:2611.41266` (`Remark 2.12` and `Conjecture 2.13`), Udrea Păun drops the row-allowability requirement ($\mathcal{C} \subseteq \mathcal{R}_n$) of the Extended Černý Conjecture (`Conjecture 2.10`, equivalent to the classical Černý Conjecture by `Theorem 2.11`) and proposes:

> **Conjecture 2.13 (More Extended Černý Conjecture).** *Let $\emptyset \neq \mathcal{C} \subseteq N_n$ be a finite set, $n \ge 2$. If $\mathcal{C}$ is a Markov set (i.e., admits a finite product with a strictly positive column), then there exists a Markov product of matrices from $\mathcal{C}$ having length at most $(n - 1)^2$.*

We **completely refute Conjecture 2.13** by constructing **three explicit infinite counterexample families** of $(0,1)$-matrices in $N_n^{(0,1)}$, proving that dropping row-allowability — even for a **single** matrix in a **3-matrix** set — shatters the quadratic $(n-1)^2$ bound both **super-polynomially** (with $|\mathcal{C}| = 3$) and **exponentially** ($\Theta(3^{n/3})$ for every integer $n \ge 15$):

1. **All-$n \ge 15$ Exponential Mixed-Radix Euler/Base-3 Counter Family (`euler_M_beats_cerny_all_ge_15`, `mixed_radix_no_shorter_markov`, `mixed_radix_exact_witness`):**
   For **every integer $n \ge 15$**, partition $\{0, \dots, n-1\}$ into $k$ blocks $B_1, \dots, B_k$ of sizes $b_1, \dots, b_k \in \{2, 3, 4\}$ maximizing $P = \prod_{j=1}^k b_j$ (all $3$'s, plus one $4$ if $n \equiv 1 \pmod 3$ or one $2$ if $n \equiv 2 \pmod 3$). Define $\mathcal{C}_n = \{A_0, Z\} \cup \{M_{i,d}\} \subseteq N_n^{(0,1)}$ ($|\mathcal{C}_n| = n - k + 2 \le \lceil 2n/3 \rceil + 2$):
   - $A_0$ has a single nonzero column (`col 0`) with $1$'s at the base state of every block;
   - $M_{i,d}$ ($0 \le i < k, 0 \le d < b_i - 1$) is a partial permutation matrix advancing block $i$ from digit $d \to d+1$ when all lower blocks $j < i$ are at $b_j - 1$ (resetting them to $0$) and leaving upper blocks $j > i$ fixed;
   - $Z \in S_n^{(0,1)}$ is a **row-stochastic** $(0,1)$-matrix whose column $b_j - 1$ of block $j$ has $1$'s in all rows of block $j$.
   Then $\mathcal{C}_n$ is a Markov set whose **exact** shortest Markov product length is
   $$L_{\min}(\mathcal{C}_n) = M(n) + 1 = \begin{cases} 3^{n/3} + 1 & n \equiv 0 \pmod 3, \\ 4 \cdot 3^{(n-4)/3} + 1 & n \equiv 1 \pmod 3, \\ 2 \cdot 3^{(n-2)/3} + 1 & n \equiv 2 \pmod 3, \end{cases}$$
   which strictly exceeds $(n - 1)^2$ for **every integer $n \ge 15$**:
   - $n = 15$: $L_{\min} = 244 > 196 = 14^2$ ($|\mathcal{C}_{15}| = 12$)
   - $n = 16$: $L_{\min} = 325 > 225 = 15^2$ ($|\mathcal{C}_{16}| = 13$)
   - $n = 17$: $L_{\min} = 487 > 256 = 16^2$ ($|\mathcal{C}_{17}| = 13$)
   - $n = 18$: $L_{\min} = 730 > 289 = 17^2$ ($|\mathcal{C}_{18}| = 14$).

2. **Minimal-Cardinality 3-Matrix Landau/CRT Super-Polynomial Family (`crt_3mat_beats_cerny_witnesses`, `crt_sync_time_exact`):**
   For any pairwise coprime integers $p_1, \dots, p_r \ge 2$ with $n = \sum_{i=1}^r p_i$, the **3-matrix** set $\mathcal{C} = \{A_0, G, Z\} \subseteq N_n^{(0,1)}$ — where **$G \in S_n^{(0,1)}$ is a permutation matrix (doubly stochastic)**, **$Z \in S_n^{(0,1)}$ is row-stochastic**, and **ONLY $A_0$ is non-row-allowable** — has exact shortest Markov product length
   $$L_{\min}(\{A_0, G, Z\}) = \prod_{i=1}^r p_i + 1 = \exp\!\left((1 + o(1))\sqrt{n \log n}\right) \gg (n - 1)^2.$$
   Exact BFS and explicit matrix-product verification certify:
   - $n = 19$, cycles $(3, 4, 5, 7)$: $L_{\min} = 421 > 324 = 18^2$;
   - $n = 28$, cycles $(2, 3, 5, 7, 11)$: $L_{\min} = 2311 > 729 = 27^2$;
   - $n = 41$, cycles $(2, 3, 5, 7, 11, 13)$: $L_{\min} = 30031 > 1600 = 40^2$.

3. **All-Even $n \ge 16$ Binary-Counter Family (`binary_counter_beats_cerny_all_even_ge_16`):**
   On $n = 2k$ states ($|\mathcal{C}| = k + 2$), $L_{\min} = 2^k + 1 = 2^{n/2} + 1 > (n - 1)^2$ for every even $n \ge 16$ ($n = 16: 257 > 225$).

4. **Exact Closed-Form Resolution of Păun's `Problem 1.23` and `Problem 1.24` (`paun_problem_123_identity_matrix`):**
   For any $P \in N_{m,n}$ and threshold $a > 0$, letting $r_a(V) = \#\{i \in \langle m \rangle : \sum_{j \in V} P_{ij} \ge a\}$ (and $r(V) = \#\{i \in \langle m \rangle : \exists j \in V, P_{ij} > 0\}$ for `Problem 1.23`), the exact number of valid pairs $(U, V)$ ($\emptyset \neq U \subseteq \langle m \rangle, \emptyset \neq V \subseteq \langle n \rangle$) is
   $$\#_a(P) = \sum_{\emptyset \neq V \subseteq \langle n \rangle} \left(2^{r_a(V)} - 1\right),$$
   reducing to $3^n - 2^n$ for every $n \times n$ permutation matrix (proved for all $n$ in Lean 4) and $(2^m - 1)(2^n - 1)$ for every strictly positive matrix $P \in N_{m,n}$.

### Honest Scope
Our refutation disproves **Conjecture 2.13** (*More Extended Černý Conjecture*, $\mathcal{C} \subseteq N_n$). It does **not** affect the classical Černý Conjecture (`Conjecture 2.6`) or its row-allowable equivalent `Conjecture 2.10` ($\mathcal{C} \subseteq \mathcal{R}_n$), since $A_0$ is intentionally non-row-allowable.

---

## 2. Verification Summary

- **Python verifier:** `src/verify_paun_cerny_refutation.py` (`python -W error`, pure stdlib, AST audit `0/0/0`, `SHA256-16: 59a83202e1a3fff6`, `0.59s`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 kernel:** `lean/PaunCernyRefutation.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.53s`, 7/7 theorems `#print axioms`-audited, 1 axiom-free).
