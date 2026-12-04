# Matrices over Common Meadows (`arXiv:2612.06058`) — Audit, Five Independent Counterexamples/Errata, Repairs & Constructive Lean 4.36.0 Formalization

- **Paper:** João Dias, Bruno Dinis, Pedro Macias Marques & Jacinto Rebelo, *Matrices over common meadows*, `arXiv:2612.06058` (`math.RA`, Dec 2026).
- **Verifier:** [verify_matrices_common_meadows.py](src/verify_matrices_common_meadows.py) (`python -W error`, zero floats, `OVERALL: ALL PASS`, `1,608 ms`, SHA-256 `de51206f97b6f7013f5f8534889e7f55d688acb2334e2a9222b8a9ad0756d7bb`).
- **Lean 4.36.0 Formalization:** [MatricesCommonMeadows.lean](lean/MatricesCommonMeadows.lean) (20 theorems, zero external dependencies, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

A common meadow $M$ is a commutative, associative ring-like structure equipped with a total inverse $x^{-1}$ satisfying $0^{-1} = \mathbf{a}$ (an absorbing error element) and $x \cdot x^{-1} = 1 + 0 \cdot x^{-1}$, which decomposes as a disjoint union $M = \bigsqcup_{z \in 0 \cdot M} M_z$ of commutative unital rings indexed by a semilattice of zero-terms $0 \cdot M$. Dias, Dinis, Macias Marques & Rebelo develop matrix operations, determinants, Laplace expansion, adjoints, inverses, and $\Psi_z$-projections over common meadows.

Our systematic exact audit — spanning an abstract Lean 4 `CommonMeadow` formalization, exhaustive verification over all $81$ $2\times 2$ matrices and all $6{,}561$ pairs in $M_1 = \mathbb{F}_2 \sqcup \{\mathbf{a}\}$, exhaustive/exact verification over the 12-element non-linear lattice meadow $M_2 = (\mathbb{Z}/6\mathbb{Z} \to \{\mathbb{F}_2, \mathbb{F}_3\} \to \{\mathbf{a}\})$ ($20{,}736$ $2\times 2$ matrices + $3\times 3$ suites), and exact rational verification over $M_3 = (\mathbb{Z} \to \mathbb{Q} \to \{\mathbf{a}\})$ — **confirms the core matrix-calculus framework (Sections 3–6) while uncovering five independent mathematical bugs/errata (F1–F5), including two false theorems and one universally false displayed identity, together with exact repairs.**

---

## Five Independent Audit Findings & Exact Repairs

### F1 — False Theorem: Lemma 6.8 (`L:adjinMz`, lines 1921–1953) Fails at $n = 2$ (Breaking Proposition 6.9(2)'s Proof at $n = 2$)
- **Paper Claim:** For every $n \times n$ matrix $A$ over $M$ with $z = \mathcal{Z}(A) = 0 \cdot \prod_{i,j} A_{ij}$, $\operatorname{adj}(\operatorname{adj} A) \in \mathcal{M}_n(M_z)$.
- **Universal Refutation (`T6` in Lean):** Over **every** non-trivial common meadow ($\mathbf{a} \ne 0$), take
  $$A = \begin{pmatrix} 1 & \mathbf{a} \\ 0 & 1 \end{pmatrix}.$$
  Then $\mathcal{Z}(A) = \mathbf{a}$, so $\mathcal{M}_2(M_{\mathbf{a}}) = \{(\mathbf{a})_{2\times 2}\}$. Yet for every $2\times 2$ matrix, $\operatorname{adj}(\operatorname{adj} A) = A$, whose $(1,1)$-entry satisfies $0 \cdot 1 = 0 \ne \mathbf{a}$. Thus $\operatorname{adj}(\operatorname{adj} A) \notin \mathcal{M}_2(M_{\mathcal{Z}(A)})$.
- **Exact Failure Rate (`T10`, `T17`):** Because $\operatorname{adj}(\operatorname{adj} A) = A$ identically at $n=2$, Lemma 6.8 fails for **every** $2\times 2$ matrix not already homogeneous in a single ring $M_z$:
  - Over $M_1 = \mathbb{F}_2 \sqcup \{\mathbf{a}\}$: **`64 / 81` (`79.01%`)** fail Lemma 6.8.
  - Over $M_2 = \mathrm{Diamond}(\mathbb{Z}/6\mathbb{Z} \to \{\mathbb{F}_2, \mathbb{F}_3\} \to \{\mathbf{a}\})$: **`19,342 / 20,736` (`93.28%`)** fail Lemma 6.8 ($12^4 - (6^4 + 2^4 + 3^4 + 1^4) = 19{,}342$).
- **Root Cause & Secondary Break:** On line 1952, for $n = 2$ the cyclic shifts $m(i+1)$ and $m(i-1)$ coincide, so each cofactor of $\operatorname{adj} A$ is a single $1\times 1$ entry of $A$ missing the remaining three entries. In Proposition 6.9(2)'s proof (`\adj(\adj A) = \det(A)^{n-2} A`), both steps $\operatorname{adj}(\operatorname{adj} A) = \Psi_z(\operatorname{adj}(\operatorname{adj} A))$ and $\det(A)^0 (A + z \cdot 0_n) = A$ fail at $n = 2$.
- **Exact Repair (`T18`):** Restrict Lemma 6.8 to **$n \ge 3$** (verified `0` failures across all $3\times 3$ matrices tested over $M_1$ and $M_2$; for $n \ge 3$, every entry of $A$ occurs in every cofactor of $\operatorname{adj} A$), and handle $n = 2$ in Proposition 6.9(2) directly via $\operatorname{adj}(\operatorname{adj} A) = A = 1 \cdot A$ (with the convention $x^0 = 1 \in M_0$).

### F2 — Universally False Equality: Proposition 5.10 (`I:Inverse matrix`, line 1588) Middle Term $\mathcal{Z}(A)^{-1}$
- **Paper Claim:** $A A^{-1} = I_n + \det(A)^{-1} 0_n = I_n + \mathcal{Z}(A)^{-1} 0_n = A^{-1} A$.
- **Universal Refutation (`T3`, `T4` in Lean):** In **every** common meadow, for any zero-term $z = 0 \cdot x$, axioms `(M3)` and $0^{-1} = \mathbf{a}$ force
  $$(0 \cdot x)^{-1} = 0^{-1} \cdot x^{-1} = \mathbf{a} \cdot x^{-1} = \mathbf{a}.$$
  Consequently $I_n + \mathcal{Z}(A)^{-1} 0_n = (\mathbf{a})_{n\times n}$ identically for **every** matrix $A$, contradicting $A A^{-1} = I_n$ for $A = I_n$ (and for all `6 / 81` invertible matrices in $\mathrm{GL}_2(\mathbb{F}_2)$ over $M_1$, `T10`).
- **Exact Repair (`T9`):** Replace $\mathcal{Z}(A)^{-1}$ with **$\mathcal{Z}(A^{-1})$**, since Theorem 5.11 gives $\mathcal{Z}(A^{-1}) = 0 \cdot \det(A^{-1}) = 0 \cdot \det(A)^{-1} = \det(A)^{-1} \cdot 0$, yielding `0 / 81` failures over $M_1$ and `0` failures across all $3\times 3$ tests over $M_1, M_2$.

### F3 — Broken Worked Example: Example 5.9 (lines 1572–1582) Uses a Singular Matrix
- **Paper Claim:** Over $M_3 = (\mathbb{Z} \to \mathbb{Q} \to \{\mathbf{a}\})$, for $A = \begin{pmatrix} (2)_1 & (0)_1 \\ (0)_1 & (0)_1 \end{pmatrix}$ the inverse is $A^{-1} = \begin{pmatrix} (1/2)_2 & (0)_2 \\ (0)_2 & (0)_2 \end{pmatrix}$.
- **Audit (`T19`):** $\det(A) = (2)_1(0)_1 - (0)_1(0)_1 = (0)_1$, hence $\det(A)^{-1} = \mathbf{a}$ and $A^{-1} = \begin{pmatrix} \mathbf{a} & \mathbf{a} \\ \mathbf{a} & \mathbf{a} \end{pmatrix}$.
- **Exact Repair:** Change $A_{22}$ to $(1)_1$, giving $\det(A) = (2)_1$, $\det(A)^{-1} = (1/2)_2$, $A^{-1} = \begin{pmatrix} (1/2)_2 & (0)_2 \\ (0)_2 & (1)_2 \end{pmatrix}$, and $A A^{-1} = I_2 + (0)_2 \cdot 0_2$.

### F4 — Missing Dimension Hypothesis: Proposition 3.2 (`P:No_id`, lines 481–488) Fails at $m = 1$ or $n = 1$
- **Paper Claim:** For all positive integers $m, n$, there is no left neutral $E \in \mathcal{M}_m(M)$ for $\mathcal{M}_{m\times n}(M)$, no right neutral $F \in \mathcal{M}_n(M)$, and no neutral element in $\mathcal{M}_n(M)$.
- **Universal Refutation (`T5`):** For $m = 1$ (any $n \ge 1$), $I_1 = (1)$ satisfies $(1) A = A$ for every $A \in \mathcal{M}_{1\times n}(M)$; for $n = 1$ (any $m \ge 1$), $I_1 = (1)$ satisfies $A (1) = A$ for every $A \in \mathcal{M}_{m\times 1}(M)$; and $\mathcal{M}_1(M) \cong M$ has two-sided neutral element $(1)$.
- **Exact Repair (`T13`):** Restrict left-neutral non-existence to $m \ge 2$, right-neutral non-existence to $n \ge 2$, and square-matrix non-existence to $n \ge 2$ (assuming non-triviality $\mathbf{a} \ne 0$). Exhaustively certified for all $81$ candidates in $\mathcal{M}_2(M_1)$ (`0` left or right neutrals).

### F5 — Order-Domain Typo in Proposition 5.12(6) & Minor Arithmetic Errata (`T20`)
- **Proposition 5.12(6) (line 1684):** States $k \ge \mathcal{Z}(A)$, whereas the partial order $\le$ is defined exclusively on zero-terms $0 \cdot M$; the exact hypothesis required in the proof (line 1732) is **$0 \cdot k \ge \mathcal{Z}(A)$** (exhaustively verified across all $81 \times 3 = 243$ pairs $(A, k)$ over $M_1$).
- **Remark after Lemma 3.5 (line 648):** For $A = \begin{pmatrix} \mathbf{a} & 0 \\ 0 & 0 \end{pmatrix}$ and $B = I_2$, $0_2 A + 0_2 B = \begin{pmatrix} \mathbf{a} & 0 \\ \mathbf{a} & 0 \end{pmatrix}$ (not $\begin{pmatrix} \mathbf{a} & 0 \\ \mathbf{a} & 1 \end{pmatrix}$; the non-equality with $0_2 AB = (\mathbf{a})_{2\times 2}$ still holds). Also Proposition 3.6(2)'s proof (line 690) writes $\sum_{t=1}^n A_{it}$ instead of $A_{ij}$ (statement itself is true).

---

## Positive Certification Summary

| Result in `arXiv:2612.06058` | Scope Certified | Python Exact | Lean 4.36.0 |
| :--- | :--- | :---: | :---: |
| All 14 Common Meadow Axioms | $M_1$ (`27`), $M_2$ (`1,728`), $M_3$ (`2,744` triples) | PASS | `T7`, `T8` |
| Prop 2.3 & Zero-Term Laws | Universal over any `CommonMeadow` | PASS | `T1`, `T2` |
| Prop 3.6(1)–(7) Zero-Matrix Laws | All `6,561` pairs in $M_1$ | PASS | `T12` |
| Prop 4.6, 4.7, Thm 4.11 (`det`, Laplace) | All `81` mats & `6,561` pairs in $M_1$; `3x3` in $M_1, M_2$ | PASS | `T9`, `T11` |
| Thm 5.3, Prop 5.4 (`R_A, C_A`), Prop 5.5(1) | All `6,561` pairs in $M_1$; `3x3` in $M_1, M_2$ | PASS | `T9`, `T11` |
| Repaired Prop 5.10, Thm 5.11, Prop 5.12(1)–(6) | All `81` mats / `6,561` pairs in $M_1$; `3x3` in $M_1, M_2$ | PASS | `T9`, `T11`, `T20` |
| Prop 6.5 (`T_z`), Prop 6.7 (`Psi_z`), Thm 6.10, Cor 6.11 | Exhaustive on $M_1$ (`9` idempotents) | PASS | `T14`, `T15`, `T16` |
| Repaired Lemma 6.8 & Prop 6.9(1),(2) ($n \ge 3$) | `204` $3\times 3$ matrices each on $M_1$ & $M_2$ (`0` fails) | PASS | `T18` |
| Findings F1–F5 Counterexamples & Repairs | Universal + $M_1, M_2, M_3$ exact certification | PASS | `T3`–`T6`, `T10`, `T13`, `T17`, `T19`, `T20` |
