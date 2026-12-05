# The Oka Principle for Etale Chow Groups (arXiv:2609.09871)

- **Author:** Ko Aoki
- **Core Results:**
  - **Answer to Taylor's Question in All Even Degrees (`Theorem main`):** For any complex Banach algebra `A` and any `q >= 0`, étale Chow groups yield a functorial isomorphism `CH^q_et(A) ~= H^{2q}_Bet(Sp(A); Z)`, via the filtered-colimit-preserving functor `R |-> CH^q_et(R otimes_Z Q)`.
  - **Arithmetic Fracture & Mod-p Comparison (`Lemma fiber`, `Theorem main-q-1`, `main-q-2`, `main-p`):** Combines rational comparison (`CH^q_et(A) otimes Q ~= H^{2q}_Bet(Sp(A); Q(q))` and surjectivity in `2q - 1`) with an equivalence `F_p(q)^Lic(A) ~= Gamma_Bet(Sp(A); F_p(q))` in `D(F_p)` for all primes `p`.
  - **Limitation of Ordinary Chow Groups:** While `CH^0` (Shilov) and `CH^1 ~= Pic` (Forster) hold, ordinary Chow groups fail to match `H^{2q}_Bet` already in weight `q = 2`.
- **Verification:** `verify_oka_etale_chow_banach.py` + `OkaEtaleChowBanach.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).