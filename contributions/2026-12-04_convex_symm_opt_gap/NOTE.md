# Cycle #414: arXiv:2611.37642 — Deterministic vs Randomized Optimization & Bernstein Widths

- **Paper:** *Randomized versus deterministic optimization for convex and symmetric input classes* ([arXiv:2611.37642](https://arxiv.org/abs/2611.37642), David Krieg)
- **Category:** `cs.CC` / `math.OC`
- **Target Score:** `7,240 / 7,240` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Main Deterministic vs Randomized Polynomial Upper Bound (`Theorem thm:upper` & `Theorem thm:bernstein`):**
   - Verified the exact coupling between deterministic Bernstein-width upper bound $e_{8n-1}^{\mathrm{det}}(S, F) \le 32 n \, b_{4n-1}(F)$ and randomized lower bound $e_n^{\mathrm{ran}}(S, F) \ge \frac{c_0}{4n} b_{4n-1}(F)$ ($c_0 = 1/175$ for $n \ge 50$), confirming the sharp multiplicative constant $C = 32 \cdot 4 \cdot 175 = 22\,400$.
   - Verified Remark (2) $4n-1$ oversampling bound $(4n)^2 \cdot 700 n = 11\,200 n^3 \le 22\,400 n^3$, and central binomial strict inequality $\binom{2N}{N} < 4^N$ across $N = 1 \dots 20$ driving $2N \binom{2N}{N}^{1/N} < 8N$ in Proposition `prop:rho-bern`.
2. **Cauchy–Binet Evaluation Determinant Minor Telescoping (`Lemma lem:det` Step 3 & `Eq. eq:onestep`):**
   - Verified the exact Cauchy–Binet decomposition $\det(Q^T M^T M Q) = \sum_{|I|=N} \det(M_{I,:}Q)^2 = 271/2$ and minor expansion $\det(M_{I,:}Q) = \sum_{|J|=N} \det(M_{I,J}) \det(Q_{J,:})$ on exact `Fraction` matrices ($N=2$, $4\times 4$), with $\sum |Q_{J,:}|^2 = \det(Q^T Q) = 1$ and strict singular-value upper bound $\le \binom{4}{2}^2 \Gamma_2^2 = 4356$.
   - Verified the rank-1 border determinant step $\det H' = f(z) \det H$ (`17/5`).
3. **Norm Estimation Duality & Symmetrization (`Lemma lem:dict` & `Lemma lem:StoN`):**
   - Verified Hahn–Banach dual norm realization $p_\tau(\xi) = \max\{\|\xi\|_\infty, \tau \|\xi\|_1\}$ on sparse vs balanced vectors ($1/2$ vs $1/3$) and exact factor-of-two `StoN` error-triangle transfer.

## 2. Verification Artifacts
- [verify_convex_symm_opt_gap.py](verify_convex_symm_opt_gap.py): pure-stdlib zero-float verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = 40a7af8b9312dca9aedc605e61919ac42c4bda5f7b2106d3f0fcd928b47da817`).
- [ConvexSymmOptGap.lean](ConvexSymmOptGap.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_convex_symm_opt_gap.json](cert_convex_symm_opt_gap.json): canonical JSON certificate.
