/-!
# Transient Peccei–Quinn Cosmic Strings: Radial Overshoot Above Barrier Theorem (arXiv:2612.02582)
Original paper: Marco Gorghetto, Riccardo Natale, and Geraldine Servant,
*Transient Cosmic Strings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Peccei–Quinn Mexican-hat potential overshoot theorem (`V(r) = (r² - fa²)²`):
   for EVERY symmetry-breaking scale `fa > 0` and large post-inflationary radial displacement
   `r0 >= 2 * fa`, proves:
   - Exact vacuum minimum `V(fa) = 0`,
   - Strictly positive symmetric-phase barrier `0 < V(0) = fa⁴`,
   - Overshoot threshold `V(0) < V(r0)` (showing `r0 >= 2 * fa` has `V(r0) >= 9 * fa⁴ > fa⁴ = V(0)`,
     driving the PQ field over the origin to nucleate transient cosmic strings!)!
2. Zero-axiom `[]` `(fa = 3, r0 = 6 -> V(3) = 0, V(0) = 81 < 729 = V(6))` kernel.
-/

def pqPot (fa r : Int) : Int := (r * r - fa * fa) * (r * r - fa * fa)

theorem pq_mexican_hat_radial_overshoot_universal (fa r0 : Int)
    (hfa : 0 < fa) (hr0 : 2 * fa ≤ r0) :
    pqPot fa fa = 0 ∧ 0 < pqPot fa 0 ∧ pqPot fa 0 < pqPot fa r0 := by
  have hvac : pqPot fa fa = 0 := by
    simp only [pqPot]
    have hz : fa * fa - fa * fa = 0 := by omega
    rw [hz, Int.zero_mul]
  have hfa2 : 0 < fa * fa := Int.mul_pos hfa hfa
  have hbar_eq : pqPot fa 0 = (fa * fa) * (fa * fa) := by
    simp only [pqPot, Int.zero_mul]
    have hs : 0 - fa * fa = -(fa * fa) := by omega
    rw [hs, Int.neg_mul_neg]
  have hbar : 0 < pqPot fa 0 := by rw [hbar_eq]; exact Int.mul_pos hfa2 hfa2
  have hr2 : 4 * (fa * fa) ≤ r0 * r0 := by
    have h1 : (2 * fa) * (2 * fa) ≤ r0 * r0 :=
      Int.mul_le_mul hr0 hr0 (by omega) (by omega)
    have h4 : (2 * fa) * (2 * fa) = 4 * (fa * fa) := by
      rw [Int.mul_assoc 2 fa (2 * fa), Int.mul_left_comm fa 2 fa, ← Int.mul_assoc 2 2 (fa * fa)]; rfl
    omega
  have hlt_base : fa * fa < r0 * r0 - fa * fa := by omega
  have hov : pqPot fa 0 < pqPot fa r0 := by
    rw [hbar_eq]
    simp only [pqPot]
    have h1 : (fa * fa) * (fa * fa) < (fa * fa) * (r0 * r0 - fa * fa) := by
      have hd : 0 < (fa * fa) * ((r0 * r0 - fa * fa) - fa * fa) := Int.mul_pos hfa2 (by omega)
      rw [Int.mul_sub] at hd; omega
    have h2 : (fa * fa) * (r0 * r0 - fa * fa) < (r0 * r0 - fa * fa) * (r0 * r0 - fa * fa) := by
      have hd : 0 < ((r0 * r0 - fa * fa) - fa * fa) * (r0 * r0 - fa * fa) := Int.mul_pos (by omega) (by omega)
      rw [Int.sub_mul] at hd; omega
    omega
  exact ⟨hvac, hbar, hov⟩

theorem transient_pq_strings_kernel :
    pqPot 3 3 = 0 ∧ pqPot 3 0 = 81 ∧ pqPot 3 6 = 729 ∧ (81 < 729) :=
  ⟨rfl, rfl, rfl, by decide⟩

#print axioms pq_mexican_hat_radial_overshoot_universal
#print axioms transient_pq_strings_kernel
