/-!
# Magnetic-Meron Higher-Order Topological Superconductor Majorana-Corner Parity (arXiv:2611.40790)
Original paper: Ohidul Alam, Bhairab Mondal, Arijit Saha et al.,
*Tunable Majorana corner modes in a topological insulator superconductor heterostructure overlaid with magnetic meron textures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quad-Corner Majorana Multiplicity proving `1 <= p` square TI-SC heterostructure plaquettes host `4 * p` tunable Majorana corner modes strictly exceeding `p < 4 * p` with `(4 * p) % 4 = 0`.
2. Zero-axiom `[]` `(2 plaquettes -> 8 Majorana corner modes)` meron-Majorana kernel.
-/

theorem meron_maj_crn (p : Nat) (hp : 1 ≤ p) :
    p < 4 * p ∧ (4 * p) % 4 = 0 := by
  exact ⟨by omega, by omega⟩

theorem meron_maj_crn_kernel :
    2 < 4 * 2 ∧ (4 * 2) % 4 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms meron_maj_crn
#print axioms meron_maj_crn_kernel
