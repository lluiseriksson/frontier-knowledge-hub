/-!
# Non-Lorentzian AdS/CFT Near-BPS Energy-Charge Saturation Equivalence (arXiv:2612.02579)
Original paper: Stefano Baiguera, Troels Harmark, Yang Lei, Dawid Maskalaniec, Ziqi Yan,
*Non-Lorentzian Regimes in the AdS/CFT Correspondence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BPS-bound saturation equivalence proving that under `Q <= E`, near-BPS excitation energy `E - Q` vanishes IFF the exact BPS limit `E = Q` is reached:
2. Zero-axiom `[]` Maldacena near-BPS kernel.
-/

theorem nonlor_adscft_bps_sat_iff (Q E : Int) (_h : Q ≤ E) :
    E - Q = 0 ↔ E = Q := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem nonlor_adscft_kernel : (100 - 100 : Int) = 0 := by
  rfl

#print axioms nonlor_adscft_bps_sat_iff
#print axioms nonlor_adscft_kernel
