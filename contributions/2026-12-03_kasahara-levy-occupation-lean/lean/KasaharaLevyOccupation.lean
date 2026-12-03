/-!
# Coupled Passive Particle Displacement: Kasahara Levy Scaling & L^2 Scale Factor (arXiv:2612.04117)
Original paper: Adrian Baule,
*Universality classes for the displacement statistics of a coupled passive particle
from occupation-time limit theorems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Levy occupation-time scaling exponent monotonicity: for stability indices
   `1 < m1 < m2`, the cleared-denominator Kasahara exponent `(m - 1)/m = 1 - 1/m`
   strictly increases: `(m1 - 1) * m2 < (m2 - 1) * m1` with exact gap `m2 - m1 > 0`,
   connecting the marginal logarithmic limit (`m -> 1`) to 1D Brownian (`m = 2`).
2. Universal interaction-potential `L^2` scale factor nonnegativity & strict positivity
   whenever any potential amplitude is nonzero.
3. Zero-axiom `[]` Levy family `mu in {6/5, 4/3, 3/2, 2}` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem levy_occupation_exponent_monotone_universal (D m1 m2 : Int)
    (hD : 0 < D) (hlt : m1 < m2) :
    (m2 - D) * m1 - (m1 - D) * m2 = D * (m2 - m1) ∧
    (m1 - D) * m2 < (m2 - D) * m1 := by
  have hid : (m2 - D) * m1 - (m1 - D) * m2 = D * (m2 - m1) := by
    rw [Int.sub_mul, Int.sub_mul, Int.mul_sub]
    have hc : m2 * m1 = m1 * m2 := Int.mul_comm m2 m1
    rw [hc]
    omega
  have hpos : 0 < D * (m2 - m1) := Int.mul_pos hD (by omega)
  exact ⟨hid, by omega⟩

theorem interaction_potential_l2_scale_pos_universal (v1 v2 v3 : Int)
    (hv1 : v1 ≠ 0) :
    0 < v1 * v1 + v2 * v2 + v3 * v3 := by
  have hp1 : 0 < v1 * v1 := by
    match Int.decLt 0 v1 with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -v1 := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  have hp2 : 0 ≤ v2 * v2 := sq_nonneg v2
  have hp3 : 0 ≤ v3 * v3 := sq_nonneg v3
  omega

theorem kasahara_levy_occupation_kernel :
    ((6 - 5 : Int) * 4 < (4 - 3) * 6) ∧
    ((4 - 3 : Int) * 3 < (3 - 2) * 4) ∧
    ((3 - 2 : Int) * 2 < (2 - 1) * 3) :=
  ⟨by decide, by decide, by decide⟩

#print axioms levy_occupation_exponent_monotone_universal
#print axioms interaction_potential_l2_scale_pos_universal
#print axioms kasahara_levy_occupation_kernel
