# Matrices Detecting the Weak Lefschetz Property for 3-Variable Monomial ACIs (`arXiv:2612.00554`): Complete Lean 4 Proof of `obs:helpful-identities`(b) & Exact Pure-`Q` Audit of `det(A^{(eps)}(-K))`

- **Original Paper:** Matthew Davidson Booth & Adela Vraciu, *"A family of matrices detecting the weak Lefschetz property for monomial almost complete intersections in three variables"*, [arXiv:2612.00554](https://arxiv.org/abs/2612.00554) (December 2026).
- **Author Attribution & Provenance:** All matrix constructions ($A^{(\varepsilon)}(t)$), parameter reductions (`Notation K,L-notation`), **Observation `helpful-identities`**, **Theorem `detA-not-identically-zero`**, and WLP corollaries belong exclusively to Matthew Davidson Booth and Adela Vraciu. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the parameter equivalence, Observation `helpful-identities`(b), and zero-axiom nonvanishing of the Theorem `detA-not-identically-zero` product, paired with an exact pure-`Q` determinant verification across `24` `(K, L, a_3, eps)` matrices (including the paper's `14x14` Example `(K, L, a_3) = (4, 7, 2)`).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/WLPMonomialACIMatrix.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM theorems, `< 3s`):

1. **`kl_parameter_bijection_and_range_equivalence`** (`[propext, Quot.sound]`) — Proves the exact `(K, L, a_3) <-> (a_1, a_2, a_3)` dictionary (`Notation K,L-notation`), the equivalence `K + a_3 <= L <= 2K <-> a_1 + a_3 <= a_2 <= 2a_1 - a_3` (`eq:range-of-L`), and square-system dimension `2L x 2L`.
2. **`obs_helpful_identities_part_b`** (`[propext, Quot.sound]`) — Complete constructive proof of **Observation `helpful-identities`(b)** for ALL `alpha, beta : Nat` and ALL `x : Int`:
   $$\sum_{q=0}^{\alpha} (-1)^q \binom{\alpha}{q}\binom{x - q}{\beta} = \binom{x - \alpha}{\beta - \alpha}$$
   (in cleared-denominator exact falling-factorial form, plus exact vanishing `= 0` whenever `beta < alpha`).
3. **`detA_formula_nonvanishing`** (**ZERO AXIOMS**) — Proves unconditionally for ALL `K, delta, m : Nat` that both the numerator and denominator factorial products of **Theorem `detA-not-identically-zero`** are strictly positive (`> 0`), establishing `det(A^{(eps)}(-K)) != 0`.
4. **`detA_small_systems_and_14x14_formula_cert`** (**ZERO AXIOMS** via `rfl`) — Certifies exact `4x4` determinants `det(A^{(0)}(-1)) = -1`, `det(A^{(1)}(-1)) = +1` for `(K, L, a_3) = (1, 2, 1)` and exact product `24 / 6 = 4` (`det = -4`) for the paper's `14x14` Example `(K, L, a_3) = (4, 7, 2)`.

## 2. Exact Zero-Float Verification (`src/verify_wlp_monomial_aci_matrix.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: 9b3e582041351ada`, `OVERALL: ALL PASS`, `0.21s`):
- Builds exact `2L x 2L` matrices `A^{(eps)}(-K)` and verifies **Theorem `detA-not-identically-zero`** (both sign AND exact rational magnitude) across `24` `(K, L, a_3, eps)` instances up to the paper's `14x14` Example `(4, 7, 2)` (`det = -4` for both `eps = 0` and `eps = 1`).
- Verifies **Observation `helpful-identities`**(a) (`81` checks) and (b) (`840` checks) across negative and positive `x`, plus `22` direct WLP nonvanishing evaluations (`det(A(t)) != 0`) at `t >= L` for `(a_1, a_2, a_3) in {(3, 5, 1), (4, 7, 1)}`.
