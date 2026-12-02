# Disproof of Miyadera's Conjecture 7.1 (Exponential & Super-Exponential Weights), Infinite Phase-Transition Cascade $C_m^*$, General-$k$ Order-$k$ Theorem $A_k^k = I_{k-1}$, and Complete $k = 4$ Tribonacci Resolution of Remark 7.2

- **Contribution:** `#305` (`Sweep #324`, `OPP-2026-12-02-351`)
- **Source Paper:** Ryohei Miyadera, *"A habit of a teacher: an exact formula for a weighted version and a computer-assisted proof of the original puzzle"*, [`arXiv:2612.00079`](https://arxiv.org/abs/2612.00079)
- **Date:** `2026-12-02`
- **Artifacts:**
  - Zero-float verifier: [`src/verify_teacher_habit_conjecture_disproof.py`](src/verify_teacher_habit_conjecture_disproof.py) (`OVERALL: ALL PASS`, SHA-256 `c913149d4ae6854653d1303ab748a040459938574f96b526b649c9f3cb492951`)
  - Certificate: [`certificates/teacher_habit_conjecture_disproof_cert.json`](certificates/teacher_habit_conjecture_disproof_cert.json)
  - Lean 4.36.0 proof: [`lean/TeacherHabitConjectureDisproof.lean`](lean/TeacherHabitConjectureDisproof.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0` in `5.15s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — `4` axiom-free, `1` `[propext]`-only)

---

## 1. Executive Summary of Four Major Results on `arXiv:2612.00079`

Miyadera (`arXiv:2612.00079`) proves the optimal strategy $\T\T\F\T\cdots\T\F\T\T$ for the proportional teacher $w(d) = d$ (Theorem A) and the uniform teacher $w \equiv 1$ (Theorem B, via Arb ball arithmetic for $n \ge 243$), and states **Conjecture 7.1** asserting that **every** nonnegative, not-identically-zero weight $w$ eventually yields the same optimal strategy $\T\T\F\T\cdots\T\F\T\T$ for all sufficiently large $n \ge n_0(w)$. He also remarks (Remark 7.2) that for "never $k$ equal answers in a row" ($k \ge 4$), the optimal strategy appears to be all-$\T$ (with a tie at $k=4, n=7, i=4$), attributing $k=3$'s behavior to the finite-order matrix identity $A^3 = I$.

We **completely disprove Conjecture 7.1** in two independent, fully constructive ways, explain exactly why Miyadera's numerical test on $w(d) = 2^d$ missed the failure, **correct Remark 7.2's misdiagnosis of $A_3^3 = I$**, and **prove Remark 7.2 completely for the $k = 4$ proportional teacher** (uncovering a strictly negative unique exception $W_4^{(4)}(7) = -8 < 0$):

1. **Elementary All-$m$ Disproof of Conjecture 7.1 (`w(d) = 2^{d^2}`, Density-$1/3$ Optimal $\F$'s):**
   - **Maximal-Surplus Uniqueness (`admissible_3m_plus_2_max_surplus_unique`):** For EVERY $m \ge 0$ and EVERY $\varepsilon \in \Adm_{3m+2}$, $d(\varepsilon) \le m + 2$, with equality **if and only if** $\varepsilon = (\T,\T,\F)^m\T\T$ ($\varepsilon_j = -1 \iff j \equiv 2 \pmod 3$, 0-indexed).
   - **Parity & Weight Gap (`surplus_parity_mod2`, `superexp_weight_2_pow_d2_gap`):** Every other admissible key on $3m+2$ has $d(\varepsilon) \le m$, and for $w(d) = 2^{d^2}$:
     $$2^{(m+2)^2} > 2^{3m+2} \cdot 2^{m^2} \ge |\Adm_{3m+2}| \cdot w(m) \qquad \forall m \ge 0.$$
   - Therefore, for **EVERY** $n = 3m + 2$ ($m \ge 1$) and EVERY $1 \le i \le n$:
     $$\operatorname{sgn}\bigl(D^{2^{d^2}}_i(3m+2)\bigr) = \begin{cases} -1 & \text{if } 3 \mid i,\\ +1 & \text{otherwise,} \end{cases}$$
     yielding $m = \frac{n-2}{3}$ optimal $\F$'s (density $1/3$) instead of just $\{3, n-2\}$ for every $n \equiv 2 \pmod 3, n \ge 8$ (`conjecture_7_1_disproved_superexp_all_3m_plus_2`).

2. **Sharp Exponential-Weight Disproof (`w(d) = 4^d`, ALL $n \ge 19$) & Infinite Phase-Transition Cascade $C_m^*$:**
   - Why did Miyadera's test of $w(d) = 2^d$ ($n \le 60$) show no large-$n$ deviations? For exponential weights $w(d) = C^d$ ($C > 1$), $\lambda_1(C) > \varphi$, so for fixed $i = L + 1$ as $n \to \infty$, $\operatorname{sgn}(D^{C^d}_i(n)) = \operatorname{sgn}(a(C) T(C)^L E v_{\mathrm{dom}}(C))$, which undergoes an **infinite cascade of sharp phase transitions** where positions $i = 3m$ (and $n + 1 - 3m$) flip permanently from $\T$ to $\F$:
     - $C_2^* \in (\frac{3548}{1000}, \frac{3549}{1000})$ ($C_2^* \approx 3.5485945$ — position $i = 6$ flips $\T \to \F$; Miyadera's $C = 2 < C_2^*$ fell below this threshold!),
     - $C_3^* \approx 7.4310791$ (position $i = 9$ flips $\T \to \F$; verified entrywise negative at $C = 10$),
     - $C_4^* \approx 11.8166562$ ($i = 12$), $C_5^* \approx 16.7083881$ ($i = 15$), $\dots$
   - **Pure Integer Perron–Frobenius Cone Proof for $w(d) = 4^d$ (ALL $n \ge 19$, Zero Complex Analysis):**
     Let $M_4 = 4 T(4) \in \mathbb{Z}_{\ge 0}^{4 \times 4}$ and $u = (25, 8, 60, 53)^{\mathsf T}$. Then $2 M_4 u = (376, 120, 906, 800)^{\mathsf T} \ge 15 u$ entrywise (`transfer_M4_cone_invariance`), giving $M_4^m \one \ge \frac{1}{60}\left(\frac{15}{2}\right)^m u$. Meanwhile $r_{18} = a_4 M_4^5 E M_4^{18}$ and $r_{22} = a_4 M_4^5 E M_4^{22}$ are **entrywise strictly negative** (`transfer_M4_r18_entrywise_neg`), with $-(r_{22} \cdot u) > 60 \cdot 2 \cdot 4^{28} F_{29}$. Since $F_{n+1}$ grows at rate $\le 7/4 < 15/8$ (`fib_growth_ratio_7_4`), we prove formally for **EVERY $n \ge 28$** (`exp_4_beats_fib_all_n_ge_28`) — and by exact integer DP for $19 \le n \le 27$ — that
     $$D^{4^d}_6(n) = D^{4^d}_{n-5}(n) < 0 \qquad \forall n \ge 19.$$
     Thus Conjecture 7.1 fails even for the simple exponential weight $w(d) = 4^d$ for every single $n \ge 19$!

3. **General-$k$ Order-$k$ Theorem $A_k^k = I_{k-1}$ (Correcting Remark 7.2):**
   - Remark 7.2 attributes $k=3$'s behavior to Lemma 3.1 ($A^3 = I$). In fact, for **EVERY** run-length limit $k \ge 2$, the $(k-1) \times (k-1)$ alternating transfer matrix $A_k$ has characteristic polynomial $(\lambda^k - 1)/(\lambda - 1)$ and satisfies **$A_k^k = I_{k-1}$** identically (`general_Ak_order_k_characteristic`, proved for arbitrary $k = m + 1 \ge 2$ via $(m+1)$-periodic cyclic-shift extension).

4. **Complete Exact Tribonacci Closed Formula & All-$n$ Sign Classification for $k = 4$ (Proportional Teacher):**
   - Solving the $3 \times 3$ Sylvester equation $Z_4 A_4 - B_4 Z_4 = A_4$ yields the exact half-integer matrix
     $$Z_4 = \frac{1}{2}\begin{pmatrix} -1 & -2 & -1 \\ 1 & 2 & -1 \\ 1 & 2 & 5 \end{pmatrix}$$
     (`k4_transfer_A4_order4_and_sylvester`), collapsing the bilinear main term to the sparse matrix $Q = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 2 & 4 \\ 0 & 4 & 2 \end{pmatrix}$ (`k4_main_bilinear_Q_identity`) and giving the exact closed Tribonacci formula for ALL $n \ge 1$ and $1 \le i \le n$ ($L = i - 1, M = n - i$, $t_0 = 1, t_1 = 1, t_2 = 2, t_{n+3} = t_{n+2}+t_{n+1}+t_n$):
     $$W_i^{(4)}(n) = 2\bigl(t_{L-1} t_{M-1} + 2 t_{L-1} t_{M-2} + 2 t_{L-2} t_{M-1} + t_{L-2} t_{M-2}\bigr) + g_4(M, L) + g_4(L, M),$$
     with period-4 boundary term $g_4(m, x)$.
   - **Complete Sign Classification (`k4_proportional_exception_n7_i4`, `k4_proportional_positive_all_other`):**
     - At $(n, i) = (7, 4)$ ($L = M = 3$), **$W_4^{(4)}(7) = -8 < 0$** (strictly negative! So $\T\T\T\mathbf{\F}\T\T\T$ is the **unique** optimal strategy against the $k=4$ proportional teacher at $n=7$, whereas the uniform teacher has a tie $D_4^{(4)}(7) = 0$).
     - For **EVERY OTHER $(n, i) \ne (7, 4)$** ($n \ge 1, 1 \le i \le n$), **$W_i^{(4)}(n) > 0$** strictly!
   - We also formally certify Miyadera's Theorem A (`k3_transfer_A3_order3_and_sylvester`, `k3_closed_formula_fib_identity`, `k3_proportional_sign_all_n_ge_7`) and Theorem 6.1 (`unified_laurent_telescoping_identity`) in Lean 4.36.0.

---

## 2. Verification Summary

- **Zero-Float Python Verifier (`python -W error src/verify_teacher_habit_conjecture_disproof.py`):**
  - Verifies exact integer DP for $w(d) = 2^{d^2}$ ($n = 3m+2 \le 29$), exact integer cone & entrywise-negative $r_{18}, r_{22}$ + DP bridge ($19 \le n \le 30$) for $w(d) = 4^d$, exact rational bisection bracket $C_2^* \in (\frac{3548}{1000}, \frac{3549}{1000})$, $C = 10$ ($i = 9$) entrywise negativity, $A_k^k = I_{k-1}$ for $k = 2..12$, and exact DP match of the closed Tribonacci formula $W_i^{(4)}(n)$ ($n = 1..18$) + sign audit ($n = 1..60$).
  - Result: `OVERALL: ALL PASS`, SHA-256 `c913149d4ae6854653d1303ab748a040459938574f96b526b649c9f3cb492951`.
- **Lean 4.36.0 Proof (`lean -DwarningAsError=true lean/TeacherHabitConjectureDisproof.lean`):**
  - **`20/20` public theorems**, zero external imports, `LEAN_EXIT=0` (`5.15s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`4` axiom-free, `1` `[propext]`-only, `15` `[propext, Quot.sound]`).
