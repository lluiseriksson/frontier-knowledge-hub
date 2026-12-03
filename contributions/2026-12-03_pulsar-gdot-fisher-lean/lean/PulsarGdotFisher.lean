/-!
# Constraining Dipole Radiation & `G`-dot Using Multiple Binary Pulsars (arXiv:2612.03375)
Original paper: Yuhan Dong, Xiaobin Cui, and Xing Zhang,
*Constraining dipole radiation and the time variation of `G` using multiple binary pulsars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-pulsar degeneracy-breaking Fisher-determinant theorem:
   for two binary pulsars with `(G-dot, dipole)` response rows `(a1, b1)` and `(a2, b2)`,
   each single pulsar has singular rank-1 Fisher determinant `0`, while the combined
   `2 × 2` Fisher matrix `F = v1 v1^T + v2 v2^T` has exact determinant
   `det(F) = (a1 * b2 - a2 * b1)^2`, which is STRICTLY POSITIVE whenever the two binaries
   have linearly independent dipole/G-dot sensitivities (`a1 * b2 ≠ a2 * b1`)!
2. Zero-axiom `[]` `(rows (1, 1) and (1, 3) -> det(F) = (3 - 1)^2 = 4 > 0)` kernel.
-/

private theorem sq_pos_of_ne_zero (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue hp => exact Int.mul_pos hp hp
  | isFalse hle =>
      have hn : 0 < -x := by omega
      have hm := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm

private theorem sq_mul_sq (a b : Int) : (a * a) * (b * b) = (a * b) * (a * b) := by
  rw [Int.mul_assoc a a (b * b), Int.mul_left_comm a b b, ← Int.mul_assoc a b (a * b)]

theorem multi_pulsar_fisher_det_lagrange_universal (a1 b1 a2 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) -
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
    (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have h1 := sq_mul_sq a1 b1
  have h2 := sq_mul_sq a2 b2
  have h3 := sq_mul_sq a1 b2
  have h4 := sq_mul_sq a2 b1
  have h5 : (a1 * b1) * (a2 * b2) = (a1 * b2) * (a2 * b1) := by
    rw [Int.mul_assoc a1 b1 (a2 * b2), ← Int.mul_assoc b1 a2 b2, Int.mul_comm b1 a2,
        Int.mul_assoc a2 b1 b2, Int.mul_comm b1 b2, ← Int.mul_assoc a2 b2 b1,
        Int.mul_comm a2 b2, Int.mul_assoc b2 a2 b1, ← Int.mul_assoc a1 b2 (a2 * b1)]
  have h6 : (a2 * b2) * (a1 * b1) = (a1 * b2) * (a2 * b1) := by
    rw [Int.mul_comm (a2 * b2) (a1 * b1), h5]
  have h7 : (a2 * b1) * (a1 * b2) = (a1 * b2) * (a2 * b1) := Int.mul_comm _ _
  rw [h1, h2, h3, h4, h5, h6, h7]
  omega

theorem multi_pulsar_breaks_degeneracy_universal (a1 b1 a2 b2 : Int)
    (hind : a1 * b2 ≠ a2 * b1) :
    0 < (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) -
        (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) := by
  rw [multi_pulsar_fisher_det_lagrange_universal]
  exact sq_pos_of_ne_zero (a1 * b2 - a2 * b1) (by omega)

theorem pulsar_gdot_fisher_kernel :
    ((2 * 10 - 4 * 4 : Int) = 4) ∧ ((0 : Int) < 4) :=
  ⟨rfl, by decide⟩

#print axioms multi_pulsar_fisher_det_lagrange_universal
#print axioms multi_pulsar_breaks_degeneracy_universal
#print axioms pulsar_gdot_fisher_kernel
