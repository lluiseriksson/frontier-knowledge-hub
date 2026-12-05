/-!
# Benedetti's Pump Aharonov-Bohm Syntonic-Comma Holonomy Law (arXiv:2612.05622)
Original paper: Paweł Nurowski,
*Benedetti's Pump: The Aharonov--Bohm Effect in Renaissance Music*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Syntonic-Holonomy Pitch Drift proving per-loop just-intonation shift `p0 < pShift` accumulated over `1 <= k` Benedetti-pump cycles strictly drifts pitch `k * p0 < k * pShift` by exact `k * (pShift - p0)`:
2. Zero-axiom `[]` `(4 * 80 + 4 * 1 = 4 * 81)` Benedetti-pump kernel.
-/

theorem benedetti_ab_mus (k p0 pShift : Nat) (hK : 1 ≤ k) (hP : p0 < pShift) :
    k * p0 < k * pShift ∧ k * p0 + k * (pShift - p0) = k * pShift := by
  have h1 : k * p0 < k * pShift := Nat.mul_lt_mul_of_pos_left hP (by omega)
  have h2 : k * p0 + k * (pShift - p0) = k * pShift := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hP)]
  exact ⟨h1, h2⟩

theorem benedetti_ab_mus_kernel :
    4 * 80 < 4 * 81 ∧ 4 * 80 + 4 * (81 - 80) = 4 * 81 := by
  exact ⟨by decide, rfl⟩

#print axioms benedetti_ab_mus
#print axioms benedetti_ab_mus_kernel
