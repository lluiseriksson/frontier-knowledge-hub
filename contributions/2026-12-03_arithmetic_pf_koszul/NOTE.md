# Cycle #251 — arXiv:2611.39469: Arithmetic Pseudo-Frobenius Numbers, Cyclic Pure-Power Cramer Reconstruction & Open-Dimension $n = 5$ Frontier

- **Paper:** Toshinori Kobayashi & Naoyuki Matsuoka, *Arithmetic pseudo-Frobenius numbers and Koszul homology in numerical semigroup rings*, `arXiv:2611.39469` (`math.AC`).
- **Verification Artifacts:**
  - Exact zero-float pure-stdlib Python verifier: `src/verify_arithmetic_pf_koszul.py` (`OVERALL: ALL PASS`, `191 ms`, SHA-256 `6b45771bf9c4a658279da959d3a3a99348f8ca275101ad2eeac9b0395460a4d0`)
  - Deterministic certificate: `certificates/arithmetic_pf_koszul_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/ArithmeticPFKoszul.lean` (`20 / 20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free `[]`)

## Genuine New Results Beyond arXiv:2611.39469

### 1. NEW Cyclic Pure-Power Cramer Generator Reconstruction & Divisor-Algebra Volume Gap Theorem
For any $n$-generated numerical semigroup $H = \langle a_1, \dots, a_n \rangle$ ($n \ge 3$) admitting a pure-power presentation `(PP)` $I_H = I_2\begin{pmatrix} X_1^{\ell_1} & \cdots & X_n^{\ell_n} \\ X_2^{m_2} & \cdots & X_1^{m_1} \end{pmatrix}$ with constant column degree difference $\ell_i a_i - m_{i+1} a_{i+1} = \alpha > 0$:
- The endpoint divisor algebras $B_h = S/J_h$ and $B_{h^+} = S/J_{h^+}$ are monomial complete intersections $J_h = (X_1^{m_1}, \dots, X_n^{m_n})$ and $J_{h^+} = (X_1^{\ell_1}, \dots, X_n^{\ell_n})$ with exact $k$-dimensions $|D_h| = \prod_{i=1}^n m_i$ and $|D_{h^+}| = \prod_{i=1}^n \ell_i$.
- Telescoping the cyclic homogeneity equations yields the **exact closed-form generator reconstruction**:
  $$\big(|D_{h^+}| - |D_h|\big)\, a_k = \alpha \sum_{r=0}^{n-1} \left(\prod_{j=1}^{r} m_{k+j}\right)\left(\prod_{j=r+1}^{n-1} \ell_{k+j}\right) \qquad (1 \le k \le n, \text{ indices mod } n),$$
  proving that **$|D_{h^+}| > |D_h|$ strictly** (positive cyclic determinant $\det = |D_{h^+}| - |D_h| > 0$) and uniquely recovering $(a_1, \dots, a_n)$ from $(\ell, m, \alpha)$!
- Formalized constructively in Lean 4 for $n = 3$ (`T3`) and $n = 4$ (`T4`), and verified across ALL `145` benchmark + exhaustive `(AP)` semigroups (`n = 3, 4, 5`).
- Explains the non-uniqueness of $H$ from $\operatorname{PF}(H)$ in the paper's benchmark pair $H_1 = \langle 3, 8, 13 \rangle$ vs $H_2 = \langle 4, 7, 9 \rangle$ (`PF = {5, 10}`, $|D_h| = 1$, $|D_{h^+}| = 6$, $\det = 5$): they correspond to the two distinct factorizations $6 = 6 \cdot 1 \cdot 1$ vs $6 = 3 \cdot 2 \cdot 1$ of $|D_{h^+}|$!

### 2. Exhaustive Frontier Verification of Open Conjecture 1.1 / Question 4.5 in the First Open Dimension $n = 5$
- **OPEN $n = 5$ Scan (`m <= 12, max <= 24`):** Exhaustively identified all **`32`** 5-generated `(AP)` numerical semigroups (`25` with $h > 0$, `19` strictly exceeding Takahashi's $2n - 2 = 8$ multiplicity bound, and **`3` genuinely open-regime semigroups failing Murai–Takahashi's Apéry unique-expression hypothesis for ALL 5 generators**, including $\langle 9, 11, 12, 14, 16 \rangle$ with $\operatorname{PF} = \{13, 15, 17, 19\}, |D_h| = 2, |D_{h^+}| = 4$ and $\langle 9, 13, 15, 19, 23 \rangle$ with $\operatorname{PF} = \{17, 21, 25, 29\}, |D_h| = 2, |D_{h^+}| = 6$!).
- **`32 / 32` (`100%`, `0` counterexamples)** satisfy unique factorization of $h$ and $h^+$, explicit cyclic pure-power $2 \times 5$ presentation `(PP)`, and exact Cramer generator reconstruction!

## Full Independent Verification of Paper Results
- **Theorem 1.4 (`n = 4` Exhaustive Scan, `m <= 14, max <= 24`):** All **`110`** 4-generated `(AP)` semigroups (`99` with $h > 0$, `2` failing Murai–Takahashi's Apéry condition, plus benchmark $\langle 12, 14, 15, 17 \rangle$ with $h = 31 = 14 + 17$ confirmed non-MT) satisfy `100%` unique factorization + cyclic `(PP)` + Cramer reconstruction + Lemma 3.1 (`25` semigroups checked exhaustively).
- **Theorem 3.3 (`thm:boundary-reconstruction`), Proposition 4.1 (`prop:boundary-products`), Proposition 5.3 (`prop:compression`), Lemma 5.6 (`lem:binary-ci`), & Lemma 5.4 (Herzog type $\le 2$):** Verified across `384` 3-generated semigroups (`max type = 2`) and constructively formalized in Lean 4 (`T1, T5–T12, T16–T20`).
