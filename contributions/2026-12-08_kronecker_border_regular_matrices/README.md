# Kronecker-Product Construction of Border-Regular and Triangular Matrices (`arXiv:2612.11175`)

- **Paper:** *A Kronecker-product construction of matrices with border-regularity and triangular properties* — Roswitha Hofer (`math.NT`, `math.CO`).
- **Core results verified:**
  1. **Cyclic border-regularity preservation (`Proposition 3.2`, `Theorems 3.4 & 3.5`):** Top-anchored and left-anchored cyclic contiguous square-submatrix nonsingularity ($\det \neq 0$ for all $1 \le s \le dn$ and cyclic offsets $0 \le c,r < dn$) are each closed under the Kronecker product $A \otimes B$; under $a_{0,0}^{(k)} = 1$, iterated Kronecker products $M^{(\ell)} = A^{(\ell)} \otimes \cdots \otimes A^{(1)}$ stabilize to infinite top-/left-anchored border-regular matrices.
  2. **Triangular zero-pattern closure (`Lemma 3.3`, `Theorems 3.6 & 3.7`):** Both upper-antidiagonal-triangularity ($i+j \ge m \implies a_{i,j} = 0$) and standard upper-triangularity ($i > j \implies a_{i,j} = 0$) are preserved under $A \otimes B$, while left-anchored cyclic regularity and upper-triangularity ($m > 1$) are mutually incompatible (`Remark 2.3`).
  3. **Pascal & binary Pascal matrices (`Examples 4.1–4.3`):** Verified over $H^{\otimes \ell} = \mathcal P \bmod 2$ over $\mathbb Q$ and $\mathbb F_p$, $U^{\otimes \ell}$ upper-triangular top-anchored matrices, and modular Pascal matrices $P_p = \bigl(\binom{i+j}{j} \bmod p\bigr)_{0\le i,j<p}$ over $\mathbb F_p$ via Lucas's theorem.
- **Artifacts:**
  - Exact zero-float integer & $\mathbb F_p$ verifier: [verify_kronecker_border_regular_matrices.py](./verify_kronecker_border_regular_matrices.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [KroneckerBorderRegularMatrices.lean](./lean/KroneckerBorderRegularMatrices.lean)
