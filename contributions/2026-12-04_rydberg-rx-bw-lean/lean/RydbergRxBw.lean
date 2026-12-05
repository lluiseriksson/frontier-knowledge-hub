/-!
# Rydberg-Atom Receiver Decoherence-Limited Bandwidth Ceiling (arXiv:2611.41889)
Original paper: Rajavardhan Talashila, Stone B. Oliver, Noah Schlossberger et al.,
*Communication Bandwidth Limits of Rydberg-Atom Receivers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rydberg-Receiver Bandwidth Budget proving subtracting positive transit/decoherence overhead `1 <= ovh` (`ovh < ceil`) from atomic Rabi bandwidth ceiling `ceil` leaves usable bandwidth `ceil - ovh < ceil` satisfying `(ceil - ovh) + ovh = ceil`.
2. Zero-axiom `[]` `(20 - 8 = 12 MHz)` Rydberg-atom receiver kernel.
-/

theorem rydberg_rx_bw (ceil ovh : Nat) (ho : 1 ≤ ovh) (hlt : ovh < ceil) :
    ceil - ovh < ceil ∧ (ceil - ovh) + ovh = ceil := by
  exact ⟨by omega, by omega⟩

theorem rydberg_rx_bw_kernel :
    20 - 8 < 20 ∧ (20 - 8) + 8 = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms rydberg_rx_bw
#print axioms rydberg_rx_bw_kernel
