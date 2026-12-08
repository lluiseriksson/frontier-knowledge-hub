# Nonexistence of Steiner Systems in Finite Classical Polar Spaces (`arXiv:2612.10412`)

- **Paper:** *On the nonexistence of Steiner systems in finite classical polar spaces* — Lei Xu, Tao Feng, Shikang Yu (`math.CO`).
- **Core results verified:**
  1. **Refutation of $\mathcal{S}(r-1, r, r)_Q$ for $\mathrm{U}(2r+1, q^2)$ ($r \ge 4$) and $\Omega^-(2r+2, q)$ ($r \ge 5$) (`Proposition 3.1`, `Theorem 1.2`):** Using polar subspace counts $\begin{bmatrix}r\\k\end{bmatrix}_Q = \begin{bmatrix}r\\k\end{bmatrix}_q \prod_{i=0}^{k-1}(q^{r-i+\delta}+1)$ (`Proposition 2.1`), every $\mathcal S(r-1,r,r)_Q$ gives an intriguing set $\mathcal P$ of type $r$ with $|\mathcal P| = |X|/(s^{1+\delta}+1) < |X|/2$, contradicting $q_{rr}^r = 0 \implies |\mathcal P| = |X|/2$ (`Lemma 2.1`).
  2. **Nonexistence of $\mathcal{S}(2, r, r)_{\mathrm{U}(2r+1,q^2)}$ ($r \ge 4$) (`Proposition 3.2`, `Theorem 1.2`):** Intersecting with a nonisotropic hyperplane $H = v^\perp$ yields a $1$-$(r,r,q+1)_{\mathrm{U}(2r,q^2)}$ design $\mathcal C$ of size $(q+1)(q^{2r-1}+1)$, and the submatrix $T$ of primitive idempotent $E'_r$ indexed by $\mathcal C$ violates Cauchy–Schwarz / rank positivity $(\operatorname{tr} T)^2 \le \operatorname{rank}(T) \operatorname{tr}(T^2)$ (`rank <= m'_r`? exact $\operatorname{tr}(T)^2$ vs $|\mathcal C|$-block inner sum!).
  3. **Resolution of $\mathcal{S}(t, r-1, r)_Q$ for $r \ge 5$ (`Theorem 1.3`):** Verified necessary divisibility constraints $\lambda \begin{bmatrix}r-i\\t-i\end{bmatrix}_Q \equiv 0 \pmod{\begin{bmatrix}k-i\\t-i\end{bmatrix}_q}$ across polar types $\delta \in \{-1, -\tfrac{1}{2}, 0, \tfrac{1}{2}, 1\}$ and exact Gaussian $q$-binomial identities.
- **Artifacts:**
  - Exact rational $q$-binomial, polar-design & trace-inequality verifier: [verify_polar_space_steiner_nonexistence.py](./verify_polar_space_steiner_nonexistence.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [PolarSpaceSteinerNonexistence.lean](./lean/PolarSpaceSteinerNonexistence.lean)
