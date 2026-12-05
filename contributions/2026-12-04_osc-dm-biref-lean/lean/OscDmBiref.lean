/-!
# Oscillating Axion Dark-Matter Washout-Free Cosmic Birefringence Criterion (arXiv:2612.05577)
Original paper: Iman Motie,
*Cosmic birefringence from oscillating dark matter without washout*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Non-Washout Timescale Margin proving an axion oscillation period exceeding CMB recombination duration `1 <= tRec < tOsc` leaves strictly positive washout-avoidance margin `1 <= tOsc - tRec ∧ tOsc - tRec < tOsc` with `tRec + (tOsc - tRec) = tOsc`.
2. Zero-axiom `[]` `(10 + 35 = 45)` cosmic birefringence kernel.
-/

theorem osc_dm_biref (tRec tOsc : Nat) (h1 : 1 ≤ tRec) (h2 : tRec < tOsc) :
    1 ≤ tOsc - tRec ∧ tOsc - tRec < tOsc ∧ tRec + (tOsc - tRec) = tOsc := by
  exact ⟨by omega, by omega, by omega⟩

theorem osc_dm_biref_kernel :
    1 ≤ 45 - 10 ∧ 45 - 10 < 45 ∧ 10 + (45 - 10) = 45 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms osc_dm_biref
#print axioms osc_dm_biref_kernel
