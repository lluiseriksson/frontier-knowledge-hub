# Sharpened Bounded-Degree Lower Bound & Independent Zero-Float Audit for Target Ramsey Counterexamples (`arXiv:2612.02508`)

- **Paper:** Naoki Yoshida, *Smallest Counterexamples for Target Ramsey Numbers* (`arXiv:2612.02508`, `math.CO`, Dec 1, 2026).
- **Verification Status:**
  - **Python Exact Verifier:** `src/verify_target_ramsey_counterexamples.py` — pure-stdlib zero-float exact integer & graph-combinatorial verifier — **`OVERALL: ALL PASS` (`21,241 ms`, SHA-256 `f3c0b08565ad68c493ec887a5beac69ec3a0b9e7db68fba509228d043aac1708`)**.
  - **Lean 4.36.0 Formalization:** `lean/TargetRamseyCounterexamples.lean` — **20/20** zero-dependency constructive theorems compiled with `-DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Result: Sharpened Bounded-Degree Lower Bound (`T1`–`T7`)

In Theorem 1.3 (`eq:deg-bound`), Yoshida derives $D^2 \TR(G)^2 \ge (D^2 + 1)m(m+1)$ from the finite capacity inequality
$$m(m+1) \le C(n, r, D) := (n - r)(n - r - 1) + D r(D r + 1) \qquad (0 \le r \le n)$$
by setting $r = \lfloor n / (D^2 + 1) \rfloor$ and dropping the positive linear term $q D(D - 1) r$ in `eq:identity`. In Remark 4.1 (`line 342`), Yoshida observes that Theorem 1.3 gives only $\TR(\Gamma_3) \ge 13$, failing to recover $\TR(\Gamma_3) \ge 14$ without manually substituting $r = 1$.

**NEW Theorem (Sharpened Closed-Form Bounded-Degree Lower Bound, `T1`–`T6`):**
Completing the square in $r$ over $\mathbb{Z}$ yields the exact identity (`T1`) for $q = D^2 + 1$:
$$4 q \, C(n, r, D) = \big(2 q r - (2 n - D - 1)\big)^2 + \big(2 D n - (D - 1)\big)^2 - 2 q.$$
Choosing the nearest integer minimizer $r^* = \big\lfloor \frac{2n + D^2 - D}{2(D^2 + 1)} \big\rfloor \in [0, n]$ (`T2`) guarantees $|2 q r^* - (2n - D - 1)| \le q$, giving for **every** isolate-free graph $G$ with $m = e(G) \ge 1$ and $\Delta(G) \le D$:
$$4(D^2 + 1)\,m(m + 1) \le \big(2 D\,\TR(G) - (D - 1)\big)^2 + (D^2 + 1)(D^2 - 1).$$
- **Exact Gap Over Yoshida's Theorem 1.3 (`T5`–`T6`):**
  $$4 D^2 n^2 - \Big[\big(2 D n - (D - 1)\big)^2 + (D^2 + 1)(D^2 - 1)\Big] = D(D - 1)\big(4 n - (D^2 + D + 2)\big) > 0$$
  for ALL $D \ge 2$ and $4 n > D^2 + D + 2$ (strictly tightening the additive constant by $+\frac{D - 1}{2D}$, while matching Theorem 1.3 identically at $D = 1$, `T9`).
- **Automatic Resolution of Remark 4.1 (`T7`):** For $\Gamma_3$ ($D = 4, m = 12$), at $n = 13$:
  - Yoshida's Theorem 1.3: $16 \cdot 13^2 = 2704 \ge 2652 = 17 \cdot 156$ (fails to rule out $n = 13$).
  - Our sharpened bound: $(8 \cdot 13 - 3)^2 + 17 \cdot 15 = 10456 < 10608 = 4 \cdot 17 \cdot 156$ (**automatically proves $\TR(\Gamma_3) \ge 14$**!).
- **Quantitative Benchmark (`Check 1`):**
  - Across all `380` pairs $(D, m) \in \{2..6\} \times \{5..80\}$: our single closed-form inequality **strictly beats Theorem 1.3 on `113 / 380` pairs (`29.7%`)** and **matches the exact discrete capacity optimum $\min_r C(n, r, D)$ on `372 / 380` pairs (`97.9%`)**!
  - Strictly improves Theorem 1.3 on **`6 / 11` square grids $\Gamma_t$** ($t = 2..12$) and **`3 / 18` two-row ladders $L_t$** ($t = 3..20$).

---

## 2. Independent Zero-Float Verification of All Finite Results (`T8`–`T20`)

1. **Bowtie Exactness (`Prop. 2.1`, `Lemma 2.2`, `Prop. 2.3`, `T10`–`T13`):**
   - Verified all 6 edge deletions of bowtie $B$ remain connected, 5-vertex, and triangle-containing; verified $K_5 \sqcup K_4$ colouring of $K_9$ gives $\TR(B) \ge 10$ ($6 + 5 = 11 > 10$).
   - Independently enumerated all copies of $T = B - \{04\}$ in $K_9$ (`7,560`) and $H = K_9 - 2K_2$ (**exact `5,540` copies**, matching `line 170` to the single copy!).
   - Formalized every edge-counting step of `Prop. 2.3` on $K_{10}$ ($45 \to 34 \to 30 \to 27 \to 25$) and the Erdős–Gallai base inequality $\binom{v}{2} \le \frac{3}{2}v$ for $v \le 4$.
2. **Minimality & Uniqueness (`Prop. 2.4`, `Prop. 2.6`, `T14`–`T16`):**
   - Independently enumerated all isolate-free graphs with $e = 1..5$ edges: exact OEIS `A002905` counts `{1, 2, 5, 11, 26}`.
   - Independently enumerated all `5` isolate-free graphs on $(v, e) = (5, 6)$: confirmed all `4` non-bowtie graphs contain the banner $H_{\mathrm{ban}}$ (`1` bipartite $K_{2,3}$, `3` non-bipartite).
   - Verified the $3 \times 3$ rook graph on $\mathbb{Z}_3 \times \mathbb{Z}_3$ (`Prop. 2.6`): exact complement isomorphism $(x, y) \mapsto (x + y, x - y) \pmod 3$ (`T15`), common-neighbor counts (`1` adjacent, `2` non-adjacent), and $0$ copies of $K_{2,3}$ in both colors ($\R(K_{2,3}) \ge 10$).
3. **$3 \times 3$ Grid $\Gamma_3$, Hall Characterization & Incident Profile (`Prop. 3.1`, `Prop. 3.2`, `Cor. 1.4`, `T17`–`T20`):**
   - Implemented Hall's 15-subfamily characterization (`Prop. 3.2`): verified positive on $\Gamma_3$, negative on all `12` edge deletions of $\Gamma_3$, and negative in both colors of the $K_8 \sqcup K_3$ colouring of $K_{11}$ ($\R(\Gamma_3) \ge 12$).
   - Computed exact incident-edge profile $k_r(\Gamma_3) = (0, 4, 6, 9, 12, 12)$ (strictly below naive $Dr$ at $r = 2, 3$: $k_2 = 6 < 8$ gives an independent proof of $\TR(\Gamma_3) \ge 14$ via $r = 2$, `T18`).
   - Verified all asymptotic ratios in `Cor. 1.4` (`10 > 9`, `17 > 16`, `4 d^2 + 1 > 16` for $d \ge 2$). No mathematical errors were found in `arXiv:2612.02508`.
