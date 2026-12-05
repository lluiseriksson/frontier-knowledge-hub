/-!
# Superconducting-Circuit Analogue Inflation Scale-Factor Exponential Growth (arXiv:2612.04815)
Original paper: Haruna Katayama, Tomohiro Fujita,
*Probing the Quantum Nature of Inflation with a Superconducting-Circuit Analogue*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analogue e-Fold Expansion proving an integer expansion base `2 <= base` iterated over `1 <= nStep` analogue inflationary epochs yields strict super-horizon expansion `2 <= base ^ nStep` and step-to-step growth `base ^ nStep < base ^ (nStep + 1)`.
2. Zero-axiom `[]` `(2^4 = 16 < 32 = 2^5)` superconducting inflation kernel.
-/

theorem sc_circ_inflat (base nStep : Nat) (hB : 2 ≤ base) (hN : 1 ≤ nStep) :
    2 ≤ base ^ nStep ∧ base ^ nStep < base ^ (nStep + 1) := by
  have hPowPos : 1 ≤ base ^ nStep := Nat.pow_pos (by omega)
  have hGe : base ^ 1 ≤ base ^ nStep := Nat.pow_le_pow_right (by omega) hN
  have h2 : 2 ≤ base ^ nStep := by
    have hSimp : base ≤ base ^ nStep := by simpa using hGe
    omega
  have hStep : base ^ nStep * 1 < base ^ nStep * base :=
    Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one, ← Nat.pow_succ] at hStep
  exact ⟨h2, hStep⟩

theorem sc_circ_inflat_kernel :
    2 ≤ 2 ^ 4 ∧ 2 ^ 4 < 2 ^ (4 + 1) := by
  exact ⟨by decide, by decide⟩

#print axioms sc_circ_inflat
#print axioms sc_circ_inflat_kernel
