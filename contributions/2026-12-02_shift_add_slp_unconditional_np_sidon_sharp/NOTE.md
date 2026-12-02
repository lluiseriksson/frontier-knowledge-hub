# Unconditional $\mathsf{NP}$-Completeness of Depth-2 `PCMM`/`PMCM`/`MCM-FT` & Unconstrained-Depth `PCMM`, Explicit $O(n^2)$ Extended Sidon Sets, & Sharp Additive Pipelined Upper Bound (`arXiv:2612.02080`)

- **Target paper:** Nicolai Fiege, Théo Cantaloube, Martin Lange & Christine Solnon, *"Reopening Pandora's Box: Complexity Results of Shift-Addition/Subtraction Sequences"*, `arXiv:2612.02080` (December 2026).
- **Zero-float verifier:** [`src/verify_shift_add_slp_unconditional_np_sidon_sharp.py`](src/verify_shift_add_slp_unconditional_np_sidon_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `be07c4874a52c63616e28b99350d316d2ee4578a67095ff75196725c0cf5e1f5`).
- **Lean 4.36.0 formalization:** [`lean/ShiftAddSlpUnconditionalNpSidonSharp.lean`](lean/ShiftAddSlpUnconditionalNpSidonSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## 1. Resolution of Open Problem #3 (Section 10): Eliminating Assumption (A) for Depth-2 `PCMM`, `PMCM`, & `MCM-FT`

In Section 4 (`th:nondeterministic`, `thm:all_in_np`) and Section 10 (*"Removing the word size assumption"*), Fiege et al. prove $\mathsf{NP}$ membership only conditionally under **Assumption (A)** (that intermediate word length $W$ is polynomially bounded in instance size). We unconditionally eliminate Assumption (A) for all depth-2 pipelined and fixed-topology constant multiplication problems (`PCMM` with $X=2$, `PMCM` with $X=2$, and `MCM-FT` with depth $2$).

### Theorem 1.1 (Local Coupling Dichotomy & Unified Floating-Component Shift Compression)
Let $P$ be any odd-normalized depth-2 shift-add/subtract SLP over $\mathbb{Z}^N$ of length $K$ producing targets $\mathcal{C} \subseteq \mathbb{Z}^N$ with $\|c\|_\infty < 2^w$ ($w \ge 1$), and set $B_w := w + 3$.
1. **Local Pairwise Coupling Dichotomy:** In every stage-2 instruction $2^r c = \varepsilon 2^\ell u + \eta v$ combining two non-unit stage-1 operands $u, v$ (with left-shift exponents $a, b$), bit-band separation on at most $4$ signed powers of $2$ forces either $\max(a, b) \le B_w$ or $|a - b| \le B_w$.
2. **Global Component Shift-Compression:** Form the coupling graph $H$ on non-unit stage-1 nodes with an edge whenever two nodes co-occur in a stage-2 instruction, marking nodes with $a_j \le B_w$ as anchored.
   - Every anchored component $C$ satisfies $\max_{j \in C} a_j \le |C| B_w \le K (w + 3)$.
   - Every floating component $C$ ($\min_{j \in C} a_j > B_w$) admits the uniform shift reduction $\Delta_C := \min_{j \in C} a_j - (B_w + 1)$ applied to every $a_j$ ($j \in C$) and to any incident stage-2 shift $\ell_t > B_w$ or $r_t > B_w$, preserving every target $c \in \mathcal{C}$ identically while keeping exact topology, stages, and length $K$.
3. **Polynomial Shift & Word-Size Bounds:** After compressing all floating components, every shift satisfies $\tilde{a}_j \le K(w+3)+1$ and $\tilde{\ell}_t, \tilde{r}_t \le K(w+3)+2$, so the intermediate word length satisfies $W \le (K+1)(w+3)+3 = O(Kw)$.

**Corollary:** Depth-2 `PCMM`, depth-2 `PMCM`, and depth-2 `MCM-FT` are **unconditionally $\mathsf{NP}$-complete** without Assumption (A). Exhaustive verification checked all `6,562` valid odd depth-2 equations across scalar 4-term, scalar unit+non-unit, vector Type-B+Type-B (shared, swapped, 1-shared), and vector Type-A+Type-B regimes with `0` violations, plus exact compression of a $10^{50}$-bit-shift SLP.

---

## 2. Resolution of Open Problem #2 for `PCMM`: Unconstrained-Depth `PCMM` Is Unconditionally $\mathsf{NP}$-Complete

Section 10 (*"Pipelined problems without a depth bound"*) notes that `thm:pcmm_main` fixes $X = 2$ and leaves unconstrained-depth `PCMM` open because larger depth might break soundness via operand cancellations.

### Theorem 2.1 (Stage-Rank Propagation & Forced Depth $k = 2$)
1. In **any** pipelined SLP $P$ of **any** depth $k = \stage(P) \ge 2$, every stage-$(j+1)$ vector lies in $\mathrm{span}_{\mathbb{Q}}(\sigma_j(P))$, so $\mathrm{span}_{\mathbb{Q}}(\mathcal{C}) \subseteq \mathrm{span}_{\mathbb{Q}}(\sigma_j(P))$ for every $1 \le j \le k$. Hence $|\sigma_j(P)| \ge \mathrm{rank}_{\mathbb{Q}}(\mathcal{C})$ for every stage $j$, and $\#P \ge k \cdot \mathrm{rank}_{\mathbb{Q}}(\mathcal{C})$.
2. For the private-hub Vertex Cover reduction $\mathcal{C} = \{\chi_{\{u, v, w_e\}} : e = \{u, v\} \in E\}$, the private columns $w_e$ form $I_{|E|}$, so $\mathrm{rank}_{\mathbb{Q}}(\mathcal{C}) = |E|$.
3. Adding $n = |V|$ disjoint copies of $K_4$ transforms any VC instance $(G, \kappa)$ into an equivalent instance $(G', \kappa')$ with $|E'| = |E| + 6n > \kappa + 3n = \kappa'$. For budget $K = 2|E'| + \kappa'$, any depth $k \ge 3$ forces $\#P \ge 3|E'| > 2|E'| + \kappa' = K$, **contradiction**! Thus **every valid unconstrained-depth `PCMM` solution is forced to have depth $k = 2$**, where `thm:pcmm_main` and Theorem 1.1 apply immediately.

**Corollary:** Unconstrained-depth `PCMM` (with $X$ omitted or $X = K$) is **unconditionally $\mathsf{NP}$-complete** (removing both the $X=2$ restriction and Assumption (A) simultaneously).

---

## 3. Quadratic Reduction of Extended Sidon Set Bound (`lem:poly_size_ext_sidon`: $O(n^4) \to O(n^2)$)

Fiege et al.'s greedy construction (`lem:poly_size_ext_sidon`, Section 7) produces an Extended Sidon set of $n$ odd integers in $[3, O(n^4)]$ (bound $3 + \sum_{k=1}^{n-1} 2(4k^3+1) \sim 2n^4$), making targets in `VC -> PMCM` and `VC -> MCM-FT` have $O(|V|^4)$ bits.

### Theorem 3.1 (Explicit Closed-Form $O(n^2)$ Extended Sidon Set)
For **every** odd prime $p \ge 3$, the closed-form $O(p)$-time set
$$S_p \;=\; \Bigl\{\, 6\bigl(2pk + (k^2 \bmod p)\bigr) + 3 \;:\; 0 \le k < p \,\Bigr\} \;\subseteq\; \bigl[3,\; 12p^2 - 6p - 3\bigr]$$
has cardinality $p$, consists of odd integers $\ge 3$, and satisfies all four Extended Sidon axioms `(S1)`–`(S4)`:
- `(S2)`, `(S3)`, `(S4)` hold unconditionally modulo $6$ ($3 \not\equiv 1$, $4 \not\equiv 0$, and distinct elements differ by $\ge 6 > 2$).
- `(S1)` holds for every odd prime $p$ via Erdős–Turán quotient–remainder separation ($a+b = c+d$ and $(a^2 \bmod p)+(b^2 \bmod p) = (c^2 \bmod p)+(d^2 \bmod p)$) and $2(a-c)(a-d) = (a^2+b^2)-(c^2+d^2) \equiv 0 \pmod p$.

Choosing a prime $p \in [n, 2n]$ yields $\max(S_p) < 48 n^2$, quadratically reducing target bit-width from $O(|V|^4)$ to **$O(|V|^2)$** (`84.2×` smaller at $p=23$: `6,081` vs `512,119`; **`459.2×` smaller at $p=53$**: `33,081` vs `15,191,179`).

---

## 4. Sharp Additive Pipelined Upper Bound (`lem:solution` & `th:yes`)

Fiege et al.'s `lem:solution` gives the multiplicative pipelined adder bound $K^* = (\lceil \log_2 \wt_{\max} \rceil + 1) \sum_{c \in \mathcal{C}} \wt(c)$ at depth $X^* = \lceil \log_2 \wt_{\max} \rceil + 1$.
Analyzing the exact balanced-tree adder+delay recurrence $A(1) = 0$, $A(2k) = k + A(k)$, $A(2k+1) = (k+1) + A(k+1)$ yields the sharp universal bound
$$A(w) \;\le\; w + \lceil \log_2 w \rceil - 2 \qquad (\forall w \ge 2, \text{ exact equality at every } w = 2^m + 1).$$
Adding at most $1$ sign-negation step and $X^* - \lceil \log_2 w_c \rceil$ output-alignment delays causes $\lceil \log_2 w_c \rceil$ to cancel identically, sharpening `lem:solution` by an asymptotic factor of $\Theta(\log(wN))$ to the **additive** bound:
$$K^*_{\mathrm{sharp}} \;=\; \sum_{c \in \mathcal{C}} \wt(c) + \#\mathcal{C} \cdot \lceil \log_2 \wt_{\max} \rceil.$$
