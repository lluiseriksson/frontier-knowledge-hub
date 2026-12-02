# Optimal 3-Condition Recognition, Theoretical Minimality, and First-Principles Census of the Four Five-Element Limit-Variety Semirings (`arXiv:2612.00756`)

- **Target paper:** Aifa Wang and Lili Wang, *"The four five-element additively idempotent semirings that generate limit varieties"* (`arXiv:2612.00756`, Nov 2026).
- **Exact Python verifier:** [`verify_limit_semiring5_optimal_sharp.py`](src/verify_limit_semiring5_optimal_sharp.py) — pure stdlib, zero floats, **zero external supplement files** (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `f6235443e391dae16208298d0ce83c6c41802f21002b35a166885f1e316270f5`).
- **Lean 4.36.0 formalization:** [`LimitSemiring5OptimalSharp.lean`](lean/LimitSemiring5OptimalSharp.lean) — **20/20 theorems**, zero imports, `-DwarningAsError=true`, `LEAN_EXIT=0` (`9.01s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`**.

---

## Executive Summary of Four Sharp Upgrades

### 1. Optimal 3-Condition Recognition Theorem & Exact Lower-Bound Proof of Minimality (Crushing Theorem 3.1 from 5 Conditions to 3!)
Wang & Wang's Theorem 3.1 recognizes the Ma–Yue limit variety $\mathsf{V}(S)=\mathsf{V}(T)$ among all $15{,}751$ five-element additively idempotent semirings (AIS) via **five** conditions (two failed 3-variable absorptions `F1`, `F2`, and three held 2-variable identities `H1`, `H2`, `H3` totaling 12 words / 18 symbols), checked against an external electronic supplement.

We independently enumerate **all 15 five-element join-semilattices** and **all $15{,}751$ isomorphism classes of five-element AIS from first principles** (`215 + 1199 + 524 + 700 + 1867 + 177 + 922 + 725 + 1069 + 845 + 348 + 1526 + 795 + 987 + 3852 = 15{,}751`), reproducing Theorem 3.1's funnel (`15,751 → 5,181 → 1,604 → 167 → 43 → 2`) and irredundancy excesses (`+409, +29, +1, +14, +41`) to the last digit, and prove a **strictly sharper 3-condition characterization**:

> **Theorem 1 (Optimal 3-Condition Recognition).** Among all $15{,}751$ five-element AIS, $\mathsf{V}(A) = \mathsf{V}(S)$ if and only if:
> 1. $\neg(\mathrm{F1}):\; yx^2 \not\preccurlyeq x + z + yx + zy$,
> 2. $\neg(\mathrm{F2}):\; xy \not\preccurlyeq x + xyz$,
> 3. $\mathrm{H}^*:\; x + xy \approx x^2 + xyx$ (a **single** 2-variable, 4-word identity replacing all three held identities `H1, H2, H3`).
>
> - **Exact funnel:** `15,751 → 5,181 → 1,604 → 2` (`{S, T}`), with irredundancy excesses `+299` (omit $\neg\mathrm{F1}$), `+26` (omit $\neg\mathrm{F2}$), and `+1,602` (omit $\mathrm{H}^*$).
> - **Reversed triple:** $\neg\mathrm{F1}^{\mathrm{op}}, \neg\mathrm{F2}^{\mathrm{op}}, x + yx \approx x^2 + xyx$ selects **exactly** `{S^op, T^op}` (`2 / 15,751`).
> - **Exact Theoretical Minimality (`3` is unbeatable even at order 5):** The two 4-element subdirect factors of $T \hookrightarrow f(T) \times g(T)$ separate the two maximal proper subvarieties $\mathcal{M}_1, \mathcal{M}_2 \subsetneq \mathsf{V}(S)$: $f(T)=\{0,2,3,4\} \in \mathcal{M}_1 \setminus \mathcal{M}_2$ (`F1=true, F2=false`) and $g(T)=\{0,1,3,4\} \in \mathcal{M}_2 \setminus \mathcal{M}_1$ (`F1=false, F2=true`). Lifting to order 5, we construct explicit 5-element subdirect squares
>   $$W_1 = \{(0,0),(2,2),(2,3),(3,3),(4,4)\} \le f(T)^2 \in \mathcal{M}_1 \setminus \mathcal{M}_2, \qquad W_2 = \{(0,0),(0,1),(1,1),(3,3),(4,4)\} \le g(T)^2 \in \mathcal{M}_2 \setminus \mathcal{M}_1.$$
>   Since $\mathsf{V}(W_1) \vee \mathsf{V}(W_2) = \mathsf{V}(f(T)) \vee \mathsf{V}(g(T)) = \mathsf{V}(T) = \mathsf{V}(S)$, any single identity $\phi$ holding in both $W_1$ and $W_2$ holds in $\mathsf{V}(S)$. Therefore no criterion with $\le 1$ failed identity can exclude both $W_1$ and $W_2$, forcing $|\Sigma^-| \ge 2$ and $|\Sigma^+| \ge 1$, so $|\Sigma^-| + |\Sigma^+| \ge 3$ is tight.

### 2. Pentagon $N_5$ Census, Complete `H2`-Redundancy on $N_5$, and Exact Anatomy of the Unique Near-Miss $A_{7384}$
- On the pentagon semilattice $N_5$ (`SL #8`, $|\mathrm{Aut}(N_5)| = 1$, $|\mathrm{End}_+(N_5)| = 67$), there are exactly **`1,069`** non-isomorphic five-element AIS (`funnel: 1,069 → 359 → 131 → 29 → 17 → 2`).
- Condition 4 (`H2`: $x^2y^2 \preccurlyeq x^2 + y$) is **100% redundant on $N_5$** (`0` extra survivors when omitted); all `14` algebras separated by `H2` lie on six non-pentagon join-semilattices (`5 + 3 + 2 + 2 + 1 + 1 = 14`).
- The **unique** non-$\{S,T\}$ algebra among all $15{,}751$ that passes the remaining four tests of Theorem 3.1 when omitting `H1` (`xyx ≈ xy^2`) is `$A_{7384}$` on $N_5$, differing from $T$ in **a single entry** (`2 · 3 = 3` instead of `2`, making rows `2` and `3` both `[0,1,2,3,4]`). Even `x + xy ≈ x^2 + xy^2` fails to exclude $A_{7384}$, whereas our optimal identity $\mathrm{H}^*: x + xy \approx x^2 + xyx$ kills $A_{7384}$ at the **unique** pair $(x,y)=(3,2)$ (`LHS = 2 ≠ 3 = RHS`).

### 3. Complete Congruence Lattices, 8-Element Quotient, and 2-Generated Free Algebras
- Exhaustive check over all $B_5 = 52$ partitions gives exact congruence lattice sizes: $|\mathrm{Con}(S)| = 4$ (chain with monolith $\theta_{01}$), $|\mathrm{Con}(T)| = 5$ (Boolean square $\Delta < \{\theta_{01}, \theta_{23}\} < \theta_{01,23} < \nabla$), $|\mathrm{Con}(A_{6203})| = 5$ (chain with monolith $\theta_{34}$), and $|\mathrm{Con}(A_{7805})| = 6$ (subdirectly irreducible with monolith $\theta_{24}$).
- Exact closure & surjectivity of the 8-element subsemiring $Q \le U \times B \twoheadrightarrow S$ and exact free-algebra sizes: $|M_1(S)|=|F_1(S)|=2$, $|M_2(S)|=|M_2(T)|=|M_2(A_{6203})|=8$ (10 defining semigroup relations), $|F_2(S)|=|F_2(T)|=|F_2(A_{6203})|=21$, and $|M_2(A_{7805})|=11, |F_2(A_{7805})|=24$.

### 4. Independent Finite-Automaton Certification of $A_{6203}$ ($n=1 \to n=2$ Stabilization) & $A_{7805}$ Odd/Even Cycle Parity Dichotomy
- For $A_{6203}$ (Proposition 6.1), the reachable `(D, R, B)` set already has **`25`** triples at $n=1$ (with `0` failures of $W \preccurlyeq P$ across all `25 × 5^5 = 78,125` evaluations) and stabilizes **strictly at $n=2$** (`25 → 28`, adding exactly three triples `{(1,4,1), (3,1,4), (4,1,4)}`, closed under all `28 × 25 = 700` transitions and passing all `28 × 5^5 = 87,500` evaluations with `0` failures).
- For $A_{7805}$ (Proposition 5.1), the alternating-cycle absorption $W \preccurlyeq P$ exhibits an exact parity dichotomy: `0 / 125` failures at $n=3$, **`2 / 625` failures at even $n=4$** (`(0,2,0,2)` and `(2,3,2,3)`, both yielding `P=2, W=4`), and `0 / 3,125` failures at $n=5$.
