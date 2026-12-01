# Exact `NIM(3k + 1, k)` Beyond the `n <= 3k` Boundary: Complete `{0, 1, 2}` Smith Remoteness Classification & Universal 2-Column Right-Column Non-Monotonicity Family

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (note), MIT (code & Lean 4 formalization)
- **Target Paper:** Vladimir Gurvich, Mariya Naumova, Artem Parfenov, & Mikhail Vyalyi, *Computing the Remoteness Function of Exact $\mathrm{NIM}(n, k)$ with $n \le 3k$* ([`arXiv:2611.40648`](https://arxiv.org/abs/2611.40648))

---

## 1. Background & Open Direction Addressed

In `arXiv:2611.40648`, Gurvich, Naumova, Parfenov, and Vyalyi completely determine the P-positions and Smith remoteness function $R(x)$ of the normal-play impartial game $\mathrm{Exact\ NIM}(n, k)$ (each move decreases *exactly* $k$ positive piles by arbitrary positive amounts) throughout the range $2k \le n \le 3k$ via the rank and capacity of the binary Bouton matrix (`Theorem thm:matrix`).

In `Remark 72-nonmonotone` and the `Conclusion`, they highlight the **essential right-column monotonicity property** of N-positions that underpins $2k \le n \le 3k$ (appending arbitrary less-significant binary columns to the right of an N-position's Bouton matrix preserves N-positions), note a single concrete failure in $\mathrm{NIM}(7, 2)$ — $(0^4, 1^3)$ is an N-position while $(1^4, 2^3)$ is a P-position — and ask what happens beyond the $n \le 3k$ threshold.

---

## 2. Main Results (Proven Universally for All $k \ge 2$)

Represent any $\{0, 1, 2\}$-position of $\mathrm{Exact\ NIM}(n, k)$ by the pair $(c_1, c_2)$ of counts of piles of size $1$ and $2$ (with $c_0 = n - c_1 - c_2 \ge 0$).

### Theorem 1 (Complete 6-Class Exact Smith Remoteness of $\mathrm{Exact\ NIM}(3k + 1, k)$ on $\{0, 1, 2\}$)
For **every** $k \ge 2$, the exact normal-play Smith remoteness function $R(c_1, c_2)$ of $\mathrm{Exact\ NIM}(3k + 1, k)$ on all $\{0, 1, 2\}$-positions ($c_1 + c_2 \le 3k + 1$) is given by the exact 6-class closed form:
$$
R(c_1, c_2) =
\begin{cases}
0 & \text{if } c_1 + c_2 < k, \\
1 & \text{if } k \le c_1 + c_2 < 2k, \\
2 & \text{if } c_2 < k,\; 2k \le c_1 + c_2,\; c_1 + 2c_2 \le 3k - 1, \\
4 & \text{if } \bigl(2k \le c_2 \land c_1 + c_2 \le 3k - 1\bigr) \;\lor\; \bigl(c_1 = k + 2 \land c_2 = 2k - 1\bigr), \\
5 & \text{if } 2k \le c_2 \land 3k \le c_1 + c_2 \le 3k + 1, \\
3 & \text{otherwise.}
\end{cases}
$$
In particular, the exact cardinalities of the six remoteness classes are:
- $|R = 0| = \binom{k+1}{2}$,
- $|R = 1| = \frac{k(3k+1)}{2}$,
- $|R = 2| = \binom{k+1}{2}$,
- $|R = 4| = \binom{k+1}{2} + 1$,
- $|R = 5| = 2k + 3$,
- $|R = 3| = \frac{3k^2 + 7k - 2}{2}$ (summing with all other classes to $\binom{3k+3}{2} = \frac{(3k+2)(3k+3)}{2}$).

### Theorem 2 (Sharpness of `n <= 3k` & Unique `{0, 1, 2}` Non-Monotonicity Obstruction for All $k \ge 2$)
1. **Below and at the boundary ($2k \le n \le 3k$):** The exact same 6-class formula *without* the isolated point $(k + 2, 2k - 1)$ holds on all $\{0, 1, 2\}$-positions (since $(k+2) + (2k-1) = 3k + 1 > n$), and right-column monotonicity holds everywhere on $\{0, 1, 2\}$.
2. **Immediately past the boundary ($n = 3k + 1$, all $k \ge 2$):** The isolated point
   $$y_{k, 0} = \bigl(\underbrace{1, \dots, 1}_{k + 2},\; \underbrace{2, \dots, 2}_{2k - 1}\bigr)$$
   is the **unique** $\{0, 1, 2\}$ right-column non-monotonicity obstruction in $\mathrm{Exact\ NIM}(3k + 1, k)$: its MSB $(0^{k+2}, 1^{2k-1})$ is an N-position of remoteness $R_{\mathrm{MSB}} = 1$, yet **every** legal move from $y_{k,0}$ lands in $R = 3$, certifying $R(y_{k,0}) = 4$ (a P-position!). Note that for $k = 2$, $y_{2,0} = (1^4, 2^3)$ recovers `Remark 72-nonmonotone`, whereas for $k = 3$, $(1^6, 2^4)$ is an N-position ($R = 3$) and the unique obstruction is $y_{3,0} = (1^5, 2^5)$ ($R = 4$).

### Theorem 3 (Complete 2-Column `{0, 1, 2, 3}` Non-Monotonicity Family & Sporadic $k = 2$ High-Remoteness Exceptions)
1. **Universal $k$-Element 2-Column Family:** For every $k \ge 2$ and every $0 \le t \le k - 1$, the 2-column Bouton-matrix position
   $$y_{k, t} = \bigl(\underbrace{1, \dots, 1}_{k + 2},\; \underbrace{2, \dots, 2}_{2k - 1 - t},\; \underbrace{3, \dots, 3}_{t}\bigr) \in \mathrm{Exact\ NIM}(3k + 1, k)$$
   has N-position MSB $(0^{k+2}, 1^{2k-1})$ ($R_{\mathrm{MSB}} = 1$) while $y_{k, t}$ is a P-position of exact remoteness $R(y_{k,t}) = 4$ (whereas at $t = k$, $y_{k,k}$ becomes an N-position!).
2. **Exact Exhaustive Classification (Python-certified for $k = 2, 3, 4, 5$):**
   - For $k \in \{3, 4, 5\}$, the $k$ positions $\{y_{k,0}, \dots, y_{k,k-1}\}$ are **100% of all** 2-column ($\{0, 1, 2, 3\}$) right-column non-monotonicity obstructions in $\mathrm{Exact\ NIM}(3k+1, k)$.
   - At $k = 2$ ($\mathrm{NIM}(7, 2)$), there are **3 sporadic high-remoteness exceptions** alongside $y_{2,0} = (1^4, 2^3)$ and $y_{2,1} = (1^4, 2^2, 3)$: namely $(2^4, 3^3)$ ($R = 8$), $(2^3, 3^4)$ ($R = 8$), and $(3^7)$ ($R = 10$), all having MSB $(1^7)$ ($R_{\mathrm{MSB}} = 3$).
3. **Next Step Beyond the Boundary ($n = 3k + 2$):** On $\{0, 1, 2\}$, for every $k \in \{3, \dots, 8\}$ there are exactly **3** non-monotone P-positions — $(0, 1^{k+2}, 2^{2k-1})$, $(1^{k+3}, 2^{2k-1})$, and $(1^{k+4}, 2^{2k-2})$ (all $R = 4$) — whereas at $k = 2$ ($\mathrm{NIM}(8, 2)$, where $n = 4k$), remoteness $R = 6$ emerges at $(1, 2^7)$ and $(1^2, 2^6)$.

---

## 3. Verification & Formalization Artifacts

1. **Zero-Float Pure-Stdlib Python Verifier:** `src/verify_exact_nim_3k1_remoteness.py`
   - AST-audited (`0` float literals, `0` float calls, `0` non-stdlib imports).
   - Verifies Theorem 1 exhaustively by exact game-tree DP for all $k = 2 \dots 15$ (`6,510` states, `SHA256-16: 1d2e721183104e7a`), exact class-cardinality formulas, $2k \le n \le 3k$ sharpness ($k = 2 \dots 8$, `5,698` states), complete 2-column $\{0, 1, 2, 3\}$ non-monotonicity census ($k = 2 \dots 5$), and $n = 3k + 2$ ($k = 2 \dots 8$).
2. **Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Kernel Proof:** `lean/ExactNim3k1Remoteness.lean`
   - Proves **universally for all $k \ge 2$** the complete 6-class exact Smith remoteness game-transition characterization (`r0_terminal_no_move`, `r1_wins_in_one`, `r2_all_moves_to_r1`, `r3_no_move_to_r0_and_explicit_move_to_r2`, `r4_anomaly_all_moves_to_r3_and_nonmonotone`, `r4_standard_all_moves_odd_and_r5_to_r4`), plus the exact class-cardinality sum identity and the axiom-free finite kernel certificate for `NIM(7, 2)`'s 5 two-column obstructions (including `(3^7)` at `R = 10`).

---

## 4. Scope & Honest Boundaries

- Theorems 1 and 2 are proved universally for **all** $k \ge 2$ over all $\{0, 1, 2\}$-positions of $\mathrm{Exact\ NIM}(3k+1, k)$ in Lean 4 without `Classical.choice`.
- Theorem 3's exhaustive 2-column ($\{0, 1, 2, 3\}$) non-monotonicity census is verified exhaustively for $k \in \{2, 3, 4, 5\}$; a general multi-column ($b \ge 3$ binary columns) closed-form remoteness formula for $\mathrm{Exact\ NIM}(3k + 1, k)$ remains open.
