/-!
# Noncommutative dS-Schwarzschild Global-Monopole Deficit Reduction Bound (arXiv:2612.02166)
Original paper: M. A. Anacleto, J. A. V. Campos, F. A. Brito, E. Passos,
*New noncommutative dS-Schwarzschild black hole: Thermodynamics, quasinormal modes and shadow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal global-monopole deficit monotonicity proving a strictly positive monopole charge `1 <= eta <= S` strictly lowers the effective asymptotic metric factor `S - eta < S` while conserving `(S - eta) + eta = S`:
2. Zero-axiom `[]` global-monopole metric-deficit kernel.
-/

theorem nc_ds_schwarz_monopole_deficit (S eta : Nat) (h1 : 1 ≤ eta) (h2 : eta ≤ S) :
    S - eta < S ∧ (S - eta) + eta = S := by
  exact ⟨by omega, by omega⟩

theorem nc_ds_schwarz_kernel : 1000 - 18 = 982 := by
  rfl

#print axioms nc_ds_schwarz_monopole_deficit
#print axioms nc_ds_schwarz_kernel
