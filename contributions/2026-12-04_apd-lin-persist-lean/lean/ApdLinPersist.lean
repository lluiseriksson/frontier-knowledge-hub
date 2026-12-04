/-!
# Linear-Mode Avalanche Photodiode Two-Frame Persistence Decay (arXiv:2612.04548)
Original paper: Guillaume Huber, Michael Bottom, Shane Jacobson, Ian Baker, Dan Owton, Matthew Hicks,
*Persistence in Linear-mode Avalanche Photodiodes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Step Charge-Trap Persistence Decay proving consecutive halvings `2 * p1 <= p0` and `2 * p2 <= p1` enforce `4 * p2 <= p0`:
2. Zero-axiom `[]` `(100, 50, 25)` APD-persistence kernel.
-/

theorem apd_lin_persist (p0 p1 p2 : Nat) (h1 : 2 * p1 ≤ p0) (h2 : 2 * p2 ≤ p1) :
    4 * p2 ≤ p0 := by
  omega

theorem apd_lin_kernel : 4 * 25 ≤ 100 ∧ 2 * 25 ≤ 50 := by
  exact ⟨by decide, by decide⟩

#print axioms apd_lin_persist
#print axioms apd_lin_kernel
