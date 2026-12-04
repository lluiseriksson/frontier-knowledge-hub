# Exact Part-Size Spectrum & Length-Stratified $\mathrm{UT}_n(q)$ Lower Bound for Extremal $3$-Noncrossing Set Partitions (`arXiv:2612.04923`)

- **Source Paper:** Ming Yean Lim, *Maximizing the sum of arcs and chains in $3$-noncrossing set partitions*, `arXiv:2612.04923` (`math.CO`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #265)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_noncrossing3_arcs_chains.py](src/verify_noncrossing3_arcs_chains.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 188`, SHA-256 `7bcb73522de5cb483a4eb226b699a5b57935fce691f4bdc87a3dcb698bce9b53`).
  - Deterministic certificate: [noncrossing3_arcs_chains_cert.json](certificates/noncrossing3_arcs_chains_cert.json).
  - Constructive Lean 4.36.0 proof: [Noncrossing3ArcsChains.lean](lean/Noncrossing3ArcsChains.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results

### Theorem 1 (Exact Part-Size Spectrum & $I_L \cap I_R$ Overlap Theorem — Sharpening Remark 8.6)
In Remark 8.6 (`arXiv:2612.04923`, line 1099), Lim notes that every part of an extremal $3$-noncrossing set partition $\Lambda \vdash [n]$ ($n \ge 8$) has cardinality at most $5$. Using the unique $5$-block rainbow parameterization $\lambda = (\lambda_1, \lambda_2, \lambda_3, \lambda_4, \lambda_5) \vDash n$ of Lemma 8.7:
- Every part of $\Lambda_\lambda$ intersects the middle block $B_3$ (size $\lambda_3 = \ell(\Lambda_\lambda)$) in **exactly one vertex** $p \in [1, \lambda_3]$.
- The parts receiving $2$ incoming arcs from $B_1 \to B_2 \to B_3$ correspond to the interval $I_L = [\lambda_3 - \lambda_2 + 1, \lambda_3 - \lambda_2 + \lambda_1] \subseteq [1, \lambda_3]$, and the parts sending $2$ outgoing arcs $B_3 \to B_4 \to B_5$ correspond to $I_R = [\lambda_4 - \lambda_5 + 1, \lambda_4] \subseteq [1, \lambda_3]$.
- Comparing endpoints yields the **exact overlap gap identity**:
  $$\max(I_L) - \min(I_R) = (\lambda_3 - \lambda_2 + \lambda_1) - (\lambda_4 - \lambda_5 + 1) = \overline{N} - 1 \le 0,$$
  since $\overline{N} = \lambda_1 - \lambda_2 + \lambda_3 - \lambda_4 + \lambda_5 \in \{-1, 0, 1\}$.

Consequently, for **every** extremal $3$-noncrossing set partition $\Lambda_\lambda \vdash [n]$ ($n \ge 8$):
1. **Even $n \ge 8$ ($\overline{N} = 0$):** $I_L \cap I_R = \emptyset$, so **every single part has cardinality in $\{2, 4\}$** (the maximum part size is strictly **$4$**, NEVER $5$!), with exact multiplicities
   $$c_4 = \frac{n}{2} - \lambda_3, \qquad c_2 = 2\lambda_3 - \frac{n}{2}.$$
2. **Odd $n \ge 9$ ($\overline{N} \in \{-1, +1\}$):** All parts except **one unique odd part** have size in $\{2, 4\}$, and the unique odd part has size
   - **$5$** **if and only if** $\overline{N} = +1$ and $\lambda_1 \ge 1$ and $\lambda_5 \ge 1$ (where $I_L \cap I_R$ is a unique singleton, giving $c_5 = 1$, $c_4 = \frac{n-5}{2} - (\lambda_3 - 1)$, $c_2 = 2(\lambda_3 - 1) - \frac{n-5}{2}$),
   - **$3$** otherwise ($\overline{N} = -1$, or $\overline{N} = +1$ with $\lambda_1 = 0$ or $\lambda_5 = 0$, giving $c_3 = 1$, $c_4 = \frac{n-3}{2} - (\lambda_3 - 1)$, $c_2 = 2(\lambda_3 - 1) - \frac{n-3}{2}$).
3. **Exact Enumeration $K_n^{(5)}$ of Extremal Partitions Attaining Part Size $5$:** For every odd $n = 6t + u \ge 9$,
   $$K_n^{(5)} = \begin{cases} 3t - 1 & \text{if } u = 1,\\ t & \text{if } u = 3,\\ 3t + 1 & \text{if } u = 5, \end{cases}$$
   exhaustively certified across all `452` extremal partitions for $n = 8..40$ (`n = 9..21`: `1, 4, 5, 2, 7, 8, 3`).

---

### Theorem 2 (Explicit Length-Stratified Strengthening of Remark 9.3 & Exhaustive Bell Audit $n = 1..8$)
Completing **Remark 9.3** (lines 1357–1359, *"We leave the details to the interested reader"*), combining Table 3 (`L_0(n)` of length $\lfloor n/3 \rfloor$, `L_1(n)` of length $\lfloor n/3 \rfloor + 1$, with $L_0 + L_1 = K_n$) with the arc count $|\Arc(\Lambda)| = n - \ell(\Lambda)$ yields the explicit lower bound for the number of conjugacy classes $N_n(q)$ of $\mathrm{UT}_n(q)$ ($n \ge 8$):
$$N_n(q) \ge L_0(n) (q - 1)^{\lceil 2n/3 \rceil} q^{\nu(n) - \lceil 2n/3 \rceil} + L_1(n) (q - 1)^{\lfloor 2n/3 \rfloor} q^{\nu(n) - \lfloor 2n/3 \rfloor},$$
which **strictly dominates** both eq. (2) $K_n (q - 1)^{\nu(n)}$ for all $q \ge 2, n \ge 8$ (since $\nu(n) > \lceil 2n/3 \rceil$) and eq. (1) Vera-López–Arregi whenever $K_n \ge 2$, with exact subleading $q^{\nu(n)-1}$ coefficient $-\bigl(L_0(n)\lceil 2n/3 \rceil + L_1(n)\lfloor 2n/3 \rfloor\bigr)$.

---

## 2. Complete Exact Verification (`verify_noncrossing3_arcs_chains.py` & `Noncrossing3ArcsChains.lean`)

- **Check 1 (`452` extremal partitions, $n = 8..40$):** Verified our gap identity $\max(I_L) - \min(I_R) = \overline{N} - 1$, exact part-size multiplicities $(c_2, c_3, c_4, c_5)$, exact $K_n^{(5)} \in \{3t-1, t, 3t+1\}$, Lemma 9.1 ($\ell = \lambda_3$), $3$-noncrossingness, $\nu(n)$ attainment, and all Table 3 length counts.
- **Check 2 (Exhaustive Bell-Number Audit, `5,295` set partitions for $n = 1..8$):** Independently enumerated ALL $B_1 + \dots + B_8 = 5{,}295$ set partitions, reproducing $\nu(1..8) = (0,1,2,3,4,6,7,9)$, $K_1..K_8 = (1,1,1,2,5,1,8,4)$, and pinpointing why $K_7 = 8$ is sporadic (`5` of the `8` extremal partitions at $n=7$ have $\ell_{\mathrm{even}} = 1$, escaping Lemma 5.3's $\ell_{\mathrm{even}} \ge 2$ for $n \ge 8$).
- **Check 3:** Verified Remark 9.3 length-stratified lower bound strictly dominates eqs. (1)–(2) across `69` $(n, q)$ pairs ($n = 8..30, q \in \{2, 5, 16\}$) and Lemma 4.3 period-6 `d(n)` across $n = 0..99$.
- **Lean 4.36.0 (`20/20`, `0 sorry`, `0 Classical.choice`, `2` axiom-free):** Formalizes `T1`–`T5` (overlap gap identity, even-$n$ disjointness, odd-$n$ singleton overlap, exact $c_2, c_4$ and $K_n^{(5)}$ counts), `T6`–`T10` (Lemma 3.3 & Lemma 8.4 Eisenstein algebraic identities, positive-definiteness of $x^2 - xy + y^2$, period-6 $d(n) \le 7$), and `T11`–`T20` (Lemma 8.8/8.10/9.1, Prop. 4.1 bounds, Table 3 sums, Remark 9.3 strict dominance & $\nu(n) > \lceil 2n/3 \rceil$, Lemma 5.3 transition at $n = 8$, exact Bell/$\nu$/$K_n$ counts).
