# Borel's Computation of Algebraic K-Theory Ranks via Iwasawa & Etale Cohomology (arXiv:2610.26885)

- **Author:** Jan Ole Hesse
- **Core Results:**
  - **Algebraic Proof of Borel's Rank Formula (`Theorem I-2`):** Re-proves `dim_Q K_i(O_F)_Q = r_1 + r_2` (`i == 1 mod 4`), `r_2` (`i == 3 mod 4`), `0` (`i` even) for cyclotomic fields `F = Q(mu_{l^k})` (`l` odd regular prime, `i >= 2`) via condensed Iwasawa theory and `l`-adic étale cohomology rather than regulator volumes.
  - **Derived Étale-Iwasawa Reduction (`Eq I-5`, `I-6`, `Thm I-7`):** Combines Quillen localization (`O_F -> O_F[1/l]`), Clausen-Mathew étale comparison `K(X)^_l -> K^{et}(X)^_l` (equivalence in degrees `>= max{C - 2, 0}`), and sparse `E^2`-collapse to express `dim_Q K_{2i-1}(O_F)_Q = dim_{Q_l} H^1_{et}(R, Z_l(i))_Q` via Iwasawa modules `M_infty` and `A_infty`.
- **Verification:** `verify_borel_k_ranks_iwasawa.py` + `BorelKRanksIwasawa.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
