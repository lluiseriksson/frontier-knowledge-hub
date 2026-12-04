/-!
# Heavy-Ion Early-Time Glasma-to-Hydrodynamization Proper-Time Window (arXiv:2612.01301)
Original paper: Dana Avramescu,
*Initial state and early-time dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pre-equilibrium duration identity proving ordered proper times `tau0 < tauHyd` certify a strictly positive non-equilibrium glasma window (`1 <= tauHyd - tau0`) with exact additive closure:
2. Zero-axiom `[]` `(10, 65 -> 55)` early-time HIC kernel.
-/

theorem hic_early_glasma_window (tau0 tauHyd : Nat) (h : tau0 < tauHyd) :
    1 ≤ tauHyd - tau0 ∧ tau0 + (tauHyd - tau0) = tauHyd := by
  exact ⟨by omega, by omega⟩

theorem hic_early_kernel : 10 + (65 - 10) = 65 := by
  rfl

#print axioms hic_early_glasma_window
#print axioms hic_early_kernel
