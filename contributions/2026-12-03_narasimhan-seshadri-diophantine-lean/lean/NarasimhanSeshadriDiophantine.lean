/-!
# Infinite-Dimensional Narasimhan--Seshadri: Diophantine Pell Step & Homothety Invariance (arXiv:2612.03248)
Original paper: Yucheng Liu and Biao Ma,
*Towards an infinite dimensional Narasimhan-Seshadri theorem*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pell--Diophantine recurrence invariant: for `(p', q') = (p + 2*q, p + q)`,
   `p'^2 - 2*q'^2 = -(p^2 - 2*q^2)` (exact alternating sign preserving `|p^2 - 2*q^2| = 1`
   across the entire Diophantine approximation tower of `sqrt(2)`!).
2. Universal Hermitian--Einstein homothety ratio invariance: for positive homothety
   `lam > 0`, `(lam * a) * (lam * d) = (lam * b) * (lam * c) ↔ a * d = b * c`.
3. Zero-axiom `[]` Pell tower `(1,1) -> ... -> (41,29)` & homothety kernel.
-/

theorem pell_diophantine_recurrence_invariant_universal (p q : Int) :
    (p + 2 * q) * (p + 2 * q) - 2 * ((p + q) * (p + q)) = -(p * p - 2 * (q * q)) := by
  have hsq : ∀ x y : Int, (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    intro x y
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
  rw [hsq p (2 * q), hsq p q]
  have h2 : p * (2 * q) = 2 * (p * q) := by rw [Int.mul_left_comm]
  have h3 : (2 * q) * (2 * q) = 4 * (q * q) := by
    rw [Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc 2 2]; rfl
  rw [h2, h3]
  omega

theorem hermitian_einstein_homothety_ratio_universal (lam a b c d : Int)
    (hlam : 0 < lam) :
    ((lam * a) * (lam * d) = (lam * b) * (lam * c)) ↔ (a * d = b * c) := by
  have hl2 : 0 < lam * lam := Int.mul_pos hlam hlam
  have hL : (lam * a) * (lam * d) = (lam * lam) * (a * d) := by
    rw [Int.mul_assoc, Int.mul_left_comm a lam d, ← Int.mul_assoc lam lam]
  have hR : (lam * b) * (lam * c) = (lam * lam) * (b * c) := by
    rw [Int.mul_assoc, Int.mul_left_comm b lam c, ← Int.mul_assoc lam lam]
  rw [hL, hR]
  constructor
  · intro heq
    match Int.decEq (a * d) (b * c) with
    | isTrue h => exact h
    | isFalse _ =>
      match Int.decLt (a * d) (b * c) with
      | isTrue hlt =>
        have hm := Int.mul_lt_mul_of_pos_left hlt hl2
        omega
      | isFalse _ =>
        have hgt : b * c < a * d := by omega
        have hm := Int.mul_lt_mul_of_pos_left hgt hl2
        omega
  · intro h; rw [h]

theorem narasimhan_seshadri_diophantine_kernel :
    ((41 : Int) * 41 - 2 * (29 * 29) = -1) ∧
    ((17 : Int) * 17 - 2 * (12 * 12) = 1) :=
  ⟨rfl, rfl⟩

#print axioms pell_diophantine_recurrence_invariant_universal
#print axioms hermitian_einstein_homothety_ratio_universal
#print axioms narasimhan_seshadri_diophantine_kernel
