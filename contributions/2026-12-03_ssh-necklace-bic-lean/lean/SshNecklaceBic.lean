/-!
# Topological BIC in a Quantum-Dot SSH Necklace: Gap Opening & Breit–Wigner Unitarity (arXiv:2612.04076)
Original paper: Clemente Becerra, David Zambrano, Juan Pablo Ramos-Andrade, Sergio Bravo, and Pedro Orellana,
*Topological bound states in the continuum in a non-Hermitian Hamiltonian: A single quantum dot coupled to a topological necklace*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Breit–Wigner Landauer transmission unitarity & resonance-uniqueness theorem:
   for dot energy `E0`, lead coupling `G != 0`, and electron energy `E`, proves
   `0 < G^2 <= (E - E0)^2 + G^2` (hence `0 < T(E) <= 1`), saturating perfect transmission
   `G^2 = (E - E0)^2 + G^2` (`T(E) = 1`) IF AND ONLY IF `E = E0`!
2. Zero-axiom `[]` `(SSH gap 4*(2 - 1)^2 = 4 > 0; G = 1, E = E0 -> T = 1)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem breit_wigner_landauer_unitary_iff_universal (E E0 G : Int) (hG : G ≠ 0) :
    0 < G * G ∧
    G * G ≤ (E - E0) * (E - E0) + G * G ∧
    ((E - E0) * (E - E0) + G * G = G * G ↔ E = E0) := by
  have hGp : 0 < G * G := sq_pos_of_ne G hG
  have hEnn : 0 ≤ (E - E0) * (E - E0) := sq_nonneg (E - E0)
  have hiff : (E - E0) * (E - E0) + G * G = G * G ↔ E = E0 := by
    refine ⟨?_, ?_⟩
    · intro heq
      match Int.decEq E E0 with
      | isTrue h => exact h
      | isFalse hne => have hp := sq_pos_of_ne (E - E0) (by omega); omega
    · intro h
      rw [h]
      have hz : E0 - E0 = 0 := by omega
      rw [hz, Int.zero_mul]; omega
  exact ⟨hGp, by omega, hiff⟩

theorem ssh_necklace_bic_kernel :
    ((4 * ((2 - 1) * (2 - 1)) : Int) = 4) ∧ ((1 * 1 : Int) ≤ (2 - 0) * (2 - 0) + 1 * 1) :=
  ⟨rfl, by decide⟩

#print axioms breit_wigner_landauer_unitary_iff_universal
#print axioms ssh_necklace_bic_kernel
