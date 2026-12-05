# Rational Injectivity in Equivariant KK-Theory (arXiv:2610.31174)

- **Authors:** Denghui Luo (Jilin University), Geng Tian (Liaoning University)
- **Core Result (`Theorem thm:main`):** Proves that for any countable discrete group `Gamma` and any `Gamma`-`C^*`-algebra `A`, the canonical map `pi_* : KK_*^Gamma(E Gamma, A) -> KK_*^Gamma(E_under Gamma, A)` induced by `E Gamma -> E_under Gamma` is rationally injective—strengthening Antonini-Azzali-Skandalis `[AAS20]` from real (`R`) to rational (`Q`) coefficients.
- **Proof Architecture:**
  - Uses Lück-Oliver's rational equivariant Chern character isomorphism `K_Gamma^*(X)_Q ~ H_Gamma^*(X; Q otimes R(-))` to pull back the regular-representation idempotent `eps_H = [C H]/|H| in R(H)_Q` to a natural idempotent `e_X in K_Gamma^0(X)_Q` (`e_X = 1` on free actions, `e_{Gamma/H} = eps_H` on orbits).
  - Combines compression maps, finite-subgroup transfer `tr_T o r_T`, and inductive six-term Mayer-Vietoris exact sequences over finite proper `Gamma`-CW-complexes `X` to split `j_* : KK_*^Gamma(E Gamma, A) -> KK_*^Gamma(E Gamma x E_under Gamma, A)` via rational injectivity of `(p_X)_*`.
- **Verification:** `verify_rational_injectivity_equivariant_kk.py` + `RationalInjectivityEquivariantKk.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
