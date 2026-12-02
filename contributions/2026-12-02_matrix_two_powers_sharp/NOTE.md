# Sums of Two $k$-th Powers of Invertible Matrices over Finite Fields (`arXiv:2612.00639`): Exponential Scalar Orbit Upgrade, Exact Equality Characterizations, Below-Threshold $k = 3$ Existence & Mersenne Obstruction

- **Target paper:** Gaojun Luo, Yihong Yang, Xiwang Cao, *"Matrices as Sums of two $k$-th powers of invertible matrices over finite fields"*, [`arXiv:2612.00639`](https://arxiv.org/abs/2612.00639) (`math.RA` / `math.NT`).
- **Artifacts:**
  - Exact zero-float verifier: [`src/verify_matrix_two_powers_sharp.py`](src/verify_matrix_two_powers_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `f62285e9f3cbbc1ae6bb4c6fb31e3b129a9418762eec6a76ef9ba564805170a0`)
  - Certificate JSON: [`certificates/matrix_two_powers_sharp_cert.json`](certificates/matrix_two_powers_sharp_cert.json)
  - Zero-dependency Lean 4.36.0 proof: [`lean/MatrixTwoPowersSharp.lean`](lean/MatrixTwoPowersSharp.lean) (**20/20** theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary of New Results (Answering Section 5's Three Open Problems)

In Section 5 of `arXiv:2612.00639`, Luo, Yang, and Cao pose three open problems: *(1) improving the sufficient condition for existence, (2) characterizing equality in the lower bounds for $N_k(\mathbf{A})$, and (3) determining how $N_k(\mathbf{A})$ depends on the similarity class of $\mathbf{A}$.* We deliver four concrete, kernel-verified theorems addressing all three:

### Theorem 1 — Exponential $q^{n^2 - n}$-Fold Upgrade to Theorem 1.2 for Scalar Matrices
For scalar matrices $\mathbf{A} = a \mathbf{I}_n$ ($a \in \mathbb{F}_q^\times$, $n \ge 2$), Theorem 1.2 proves only $N_k(a \mathbf{I}_n) \ge d_n^2$ (independent of $q$ and $n$).
Whenever $a$ admits a full-degree representation $u^k + v^k = a$ in $\mathbb{F}_{q^n}^\times$ (with $[\mathbb{F}_q(u^k) : \mathbb{F}_q] = n$), the multiplication matrix $\mathbf{M}_{u^k} \in \mathrm{GL}_n(\mathbb{F}_q)$ has centralizer $\mathbb{F}_{q^n}^\times$ of order $q^n - 1$, and $\mathbf{M}_{v^k} = a \mathbf{I}_n - \mathbf{M}_{u^k}$ shares the exact same stabilizer. Conjugating across $\mathrm{GL}_n(\mathbb{F}_q)/\mathbb{F}_{q^n}^\times$ yields disjoint ordered pairs $(\mathbf{S}\mathbf{M}_{u^k}\mathbf{S}^{-1}, \mathbf{S}\mathbf{M}_{v^k}\mathbf{S}^{-1})$, each admitting at least $d_n^2$ invertible $k$-th root pairs:
$$N_k(a \mathbf{I}_n) \;\ge\; d_n^2 \cdot \frac{|\mathrm{GL}_n(\mathbb{F}_q)|}{q^n - 1} \;=\; d_n^2 \cdot q^{\binom{n}{2}} \prod_{j=1}^{n-1}(q^j - 1) \;=\; \Omega\!\left(d_n^2 q^{n^2 - n}\right).$$
- **Zero-Loss Automaticity Over $\mathbb{F}_2$ for Every Prime $n$:** Since $1 + 1 = 0 \neq 1$ in $\mathbb{F}_2$ and $\mathbb{F}_{2^n}$ has no intermediate subfields for prime $n$, **every** solution of $u^k + v^k = 1$ in $\mathbb{F}_{2^n}^\times$ automatically has full degree $n$, partitioning into Frobenius orbits of size $n$. At $q = 2, n = 3, k \in \{1, 2, 3\}$, `6 / 3 = 2` orbits yield $2 \cdot 24 = \mathbf{48} = N_k(\mathbf{I}_3)$ (exact!).
- **100% Sharpness Certified:** Attained with **exact equality** at $\mathrm{M}_2(\mathbb{F}_2), k = 1$ ($N_1(\mathbf{I}_2) = 2 = 1 \cdot 2$, `2×` larger than Theorem 1.2) and $\mathrm{M}_2(\mathbb{F}_5), k = 4$ ($N_4(a \mathbf{I}_2) = 320 = 16 \cdot 20$, **`20×` larger than Theorem 1.2's `16`**!).

---

### Theorem 2 — Exact Unique-Class Equality Characterizations & Similarity-Class Spectra (Open Problems #2 & #3)
1. **Unique-Class Equality for $n \ge 3$ at $\mathrm{M}_3(\mathbb{F}_2), k = 2$:**
   Across all `14` similarity classes (`512` matrices, `12` nonscalar classes) of $\mathrm{M}_3(\mathbb{F}_2)$, $N_2(\mathbf{A})$ spans `11` distinct nonscalar values `[16, 36, 38, 40, 42, 48, 60, 62, 76, 92, 136]`. Equality $N_2(\mathbf{A}) = 16 = (q-1) d_1 d_2 d_3 q^4$ holds **if and only if $\mathbf{A} \sim \mathbf{I}_3 + \mathbf{E}_{12}$** (the unique `21`-element transvection class; every other nonscalar class has $N_2(\mathbf{A}) \ge 36$, a **`2.25×` gap**!).
2. **NEW Sharp Equality Characterization for $n = 2$ at $\mathrm{M}_2(\mathbb{F}_3), k = 2$ (Not Noted in the Paper!):**
   For $n = 2$, Theorem 1.2 gives $N_k(\mathbf{A}) \ge \max\{d_1^2, q - 1\}$ without claiming sharpness. At $(q, n, k) = (3, 2, 2)$ ($q^2 = 9 > 5$, admissible!), we prove directly in the Lean 4.36.0 kernel over all `80` nonzero matrices of $\mathrm{M}_2(\mathbb{F}_3)$ that $\min_{\text{nonscalar}} N_2(\mathbf{A}) = 4 = \max\{d_1^2, q - 1\}$ is **attained with exact equality by a UNIQUE similarity class**: the `6`-element class of $\mathbf{J} = \begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$ ($\operatorname{tr} = 0, \det = 1$, $|C_{\mathrm{GL}_2(\mathbb{F}_3)}(\mathbf{J})| = 8$).

---

### Theorem 3 — Threshold Sharpness ($k = 1, 2$), Strict Below-Threshold Existence ($k = 3$), & Mersenne Obstruction
1. **Exact Sharpness of Theorem 1.1 at $k = 1$ ($q^n > 2$) and $k = 2$ ($q^n > 5$):** Every prime power $q^n \le 2$ (`(2,1)`) fails $k = 1$, and every prime power $q^n \le 5$ (`(2,1), (3,1), (2,2), (5,1)`) fails $k = 2$ (e.g. $N_2(\mathbf{E}_{12}) = 0$ in $\mathrm{M}_2(\mathbb{F}_2)$).
2. **Strict Below-Threshold Existence for $k = 3$ ($q^n = 8, 9 \le 16$):** Whereas Theorem 1.1 requires $q^n > 16$ for $k = 3$ (sharp only at $n = 1, q = 16$ where cubes have size $5$ and $\binom{5}{2} = 10 < 15$), for $n \ge 2$ **every** nonzero matrix in $\mathrm{M}_3(\mathbb{F}_2)$ (`q^n = 8`, $\min N_3 = 12$, $N_3(\mathbf{I}_3) = 48$) **and every** nonzero matrix in $\mathrm{M}_2(\mathbb{F}_3)$ (`q^n = 9`, $\min N_3 = 6$, $N_3(\mathbf{I}_2) = 99$) is a sum of two invertible cubes!
3. **Characteristic-2 Mersenne Scalar Obstruction ($n \in \{1, 2, 3\}, k = 2^n - 1$):** For $n \in \{1, 2, 3\}$, $N_{2^n - 1}(\mathbf{I}_n) = 0$ in $\mathrm{M}_n(\mathbb{F}_2)$ because any $Z \in \mathrm{GL}_n(\mathbb{F}_2)$ with $I_n + Z$ invertible has no eigenvalue $0$ or $1$, forcing an irreducible characteristic polynomial of degree $n$ and hence $\operatorname{ord}(Z) \mid 2^n - 1$, impossible for a $(2^n-1)$-th power since $(2^n - 1) \parallel |\mathrm{GL}_n(\mathbb{F}_2)|$! (In contrast, at $n = 5, k = 31$, degree $2 + 3$ splits have order $21$ coprime to $31$.)

---

### Theorem 4 — Independent Exact Audit of Lemma 3.4 & Universal Breaz Dominance
Independently certifies all four exceptional pairs of Lemma 3.4 (`(4, 49): 3^4+3^4 \equiv 1 \pmod 7`, `(4, 53): 4^4+15^4 \equiv 1 \pmod{53}`, `(6, 421): 7^6+28^6 \equiv 1 \pmod{421}`, `(8, 1801): 1801+1-24-21\cdot 84 = 14 > 0`), proves the universal $d_n \ge 9$ floor-collapse gap $2 d (d - 9) + 9 \ge 9$, proves $(k - 1)^2(k - 2)^2 + 3k - 1 < (k - 1)^4$ universally for all $k \ge 4$, and verifies all Section 4 exception products.

---

## 2. Verification Summary

- **Python Verifier (`python -W error`):** `OVERALL: ALL PASS`, zero floats, SHA-256 `f62285e9f3cbbc1ae6bb4c6fb31e3b129a9418762eec6a76ef9ba564805170a0`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems in [`MatrixTwoPowersSharp.lean`](lean/MatrixTwoPowersSharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`.
