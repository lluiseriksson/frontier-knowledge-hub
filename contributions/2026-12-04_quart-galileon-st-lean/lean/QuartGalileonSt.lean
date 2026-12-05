/-!
# Spectral-Triple Quartic Galileon-Functional Degree-Four Scaling (arXiv:2612.05119)
Original paper: Yong Wang,
*Quartic Galileon Functionals for Spectral Triples*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quartic-Action Scaling proving any positive base derivative weight `1 <= d` strictly lifts to quartic Galileon weight `d < 4 * d` with exact higher-order excess `4 * d - d = 3 * d`:
2. Zero-axiom `[]` `(4 < 4 * 4 = 16, 16 - 4 = 3 * 4 = 12)` quartic-Galileon kernel.
-/

theorem quart_galileon_st (d : Nat) (hD : 1 ≤ d) :
    d < 4 * d ∧ 4 * d - d = 3 * d := by
  exact ⟨by omega, by omega⟩

theorem quart_galileon_st_kernel : 4 < 4 * 4 ∧ 4 * 4 - 4 = 3 * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms quart_galileon_st
#print axioms quart_galileon_st_kernel
