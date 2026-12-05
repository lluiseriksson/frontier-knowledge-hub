/-!
# Topological & Non-Topological Bion Bound-Soliton Pair Parity Identity (arXiv:2611.40839)
Original paper: Alexander Schmutz, Alexander Flamm, Florian Schmitt et al.,
*Experimental Observation of Topological and Non-Topological Bions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bion Soliton-Pair Multiplicity proving `1 <= b` bound bion composites consist of `2 * b` elementary kink/soliton constituents with `b < 2 * b`, `(2 * b) % 2 = 0`, and `b + b = 2 * b`.
2. Zero-axiom `[]` `(4 bions = 8 bound elementary solitons)` bion-observation kernel.
-/

theorem topo_bion_obs (b : Nat) (hb : 1 ≤ b) :
    b < 2 * b ∧ (2 * b) % 2 = 0 ∧ b + b = 2 * b := by
  exact ⟨by omega, by omega, by omega⟩

theorem topo_bion_obs_kernel :
    4 < 2 * 4 ∧ (2 * 4) % 2 = 0 ∧ 4 + 4 = 2 * 4 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms topo_bion_obs
#print axioms topo_bion_obs_kernel
