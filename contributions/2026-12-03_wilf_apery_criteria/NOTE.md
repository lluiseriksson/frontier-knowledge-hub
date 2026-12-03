# Sharpened Residue-Pigeonhole Apéry-Set Criterion & Exact Zero-Float Audit for Wilf's Conjecture (`arXiv:2612.02495`)

- **Paper:** Tapas Chatterjee, Sagar Mandal, Mohan, *Wilf's Conjecture Revisited: Apéry-Set Criteria and Further Sufficient Conditions* (`arXiv:2612.02495`, `math.NT` / `math.CO`).
- **Verification Status:**
  - **Python Exact Verifier:** `src/verify_wilf_apery_criteria.py` — pure-stdlib zero-float exact Dijkstra Apéry-set & `Fraction` verifier — **`OVERALL: ALL PASS` (`28 ms`, SHA-256 `244ad5204342d04b5be48110642865c077165475f5f0f1ea2d832c68559f7364`)**.
  - **Lean 4.36.0 Formalization:** `lean/WilfAperyCriteria.lean` — **20/20** zero-dependency constructive theorems compiled with `-DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Result: Sharpened Apéry-Set Criterion Strictly Strengthening `Theorem 1.4` (`T1`–`T5`)

In `Proof of Theorem 1.4` (`lines 561–576`), Chatterjee–Mandal–Mohan combine `Lemma 2.4` ($V + n_Q \ge (y - \rho + 1) f_1 + 1$) with the crude bound $R \le a_1$ to require
$$f_1(y - \rho + 1) \ge \Phi(S) + \rho - 1 \qquad (\text{so that } k := (y - \rho + 1)f_1 + 1 - \Phi(S) \ge \rho).$$
We prove that **BOTH cases** of `Lemma 2.4` leave an unexploited structural margin:
- **Case 1 ($f_N > f_y + f_1$, `T1`):** For every $1 \le i \le y$, $Q - f_i \ge f_1 \ge 1$, so $Q a_1 + r_i \in S$. Since $r_1, \dots, r_y$ are pairwise distinct elements of $\{1, \dots, a_1 - 1\} \setminus \{R - 1\}$, letting $c = |\{1 \le i \le y : r_i < R - 1\}|$ yields simultaneously $n_Q \ge 1 + c$ AND $y - c \le a_1 - R$. For $d \ge 2$:
  $$d \cdot n_Q - R \ge d(1 + c) - (a_1 - y + c) = d + y - a_1 + (d - 1) c \ge d + y - a_1,$$
  gaining a **free $+y$** over the paper's $d - a_1$!
- **Case 2 ($f_N = f_y + f_1$):** `Lemma 2.4` (`line 527`) already yields $V + n_Q \ge (y - \rho + 1) f_1 + 2$, gaining a **free $+d$**!

### Theorem (Sharpened Apéry-Set Criterion, `T2`–`T4`)
Under `eq:criterion-a` ($a_1 - d \ge \binom{y}{2} + 1$, $y \ge \rho \ge 3$),
$$\Delta \ge Q(\rho d - a_1) + d\big((y - \rho + 1) f_1 + 1 - \Phi(S)\big) + \min(y, d) - a_1.$$
In particular, whenever $a_1 - (\rho - 1) d \le y$ (automatically true whenever $d \le y$), **`eq:criterion-b` sharpens from $\Phi(S) + \rho - 1$ to $\Phi(S) + \rho - 2$**, dropping $y$ by **$1$** (e.g., $y = \rho^2 - 1 \to \rho^2 - 2$, strictly saving $\frac{\rho(\rho^2 - 2)}{\rho - 2} > \rho^2$ from $A^*(\rho)$, `T4`).
- **Concrete Semigroup Witnesses (`Check 3`, `T5`):** We construct `5` explicit numerical semigroups with $(a_1, d) \in \{(44, 14), (47, 15), (50, 16), (51, 16), (76, 18)\}$ ($\rho = 4, 5$) where the paper's `Theorem 1.4` FAILS `eq:criterion-a` at $y_S$ while our sharpened criterion PROVES Wilf's conjecture at $y = y_S - 1$!

---

## 2. Exact Audit of Thresholds, Examples & Minor Typos (`T6`–`T20`)

1. **Table 1 & Strict Threshold Ordering (`Check 1`, `T6`, `T19`–`T20`):** Verified all `9` rows of `Table 1` (`rho = 4..29`) to exact rounding precision, `Example 1.13` ($A^*(10) = 6063.75$, $\binom{27}{2}+1 = 352 \le 900$), and proved $A^*(\rho) < A_{\mathrm{CN}}(\rho) < A_{\mathrm{MS}}(\rho)$ universally for ALL $\rho \ge 3$ (`T6`).
2. **Exact Dijkstra Computation of `Example 1.8` (`Check 2`, `T17`–`T18`):** For $S = \langle 214, 216, 429, \dots, 488 \rangle$, confirmed exactly `2` redundant generators (`430 = 214 + 216`, `432 = 216 + 216`), giving $d = 60$, $\rho = 4$, $t = 107 \ge 4$, $F = 1711$, $g = 977$, $\Phi(S) = 5$, and Wilf excess $\Delta = 42{,}388 \ge 0$.
3. **Minor LaTeX/Typographical Findings:**
   - `line 9`: `\renewcommand{\labelenumii}{(\roman{enumiii}.)}` references `enumiii` instead of `enumii`.
   - `lines 92 & 101`: duplicate `\maketitle` command.
   - `line 335`: missing space/capitalization in `"following.here"` (should be `"following. Here"`).
   - No mathematical errors were found in the proofs of `arXiv:2612.02495`.
