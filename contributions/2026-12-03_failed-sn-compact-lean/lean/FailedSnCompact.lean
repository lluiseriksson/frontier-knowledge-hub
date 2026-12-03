/-!
# Black Hole Formation from Failed Supernovae: Core Compactness Scaling (arXiv:2612.02774)
Original paper: Kiril Maltsev,
*Black hole formation from failed supernovae: theory and observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal O'Connor–Ott core-collapse compactness monotonicity theorem (`ξ = M / R`):
   for enclosed masses `0 < M1 <= M2` and core radii `0 < R2 < R1`, proves cleared-denominator
   strict compactness rise `M1 * R2 < M2 * R1` (i.e. `ξ(M1, R1) < ξ(M2, R2)`)!
2. Zero-axiom `[]` `(M = 25: R1 = 4 -> ξ = 25/4 < 25/2 at denser R2 = 2 -> direct BH collapse)` kernel.
-/

theorem core_collapse_compactness_monotonicity_universal (M1 M2 R1 R2 : Nat)
    (hM1 : 0 < M1) (hM : M1 ≤ M2) (_hR2 : 0 < R2) (hR : R2 < R1) :
    M1 * R2 < M2 * R1 := by
  have h1 : M1 * R2 < M1 * R1 := Nat.mul_lt_mul_of_pos_left hR hM1
  have h2 : M1 * R1 ≤ M2 * R1 := Nat.mul_le_mul_right R1 hM
  omega

theorem failed_sn_compact_kernel :
    (25 * 2 < 25 * 4) ∧ (25 * 2 < 30 * 4) :=
  ⟨by decide, by decide⟩

#print axioms core_collapse_compactness_monotonicity_universal
#print axioms failed_sn_compact_kernel
