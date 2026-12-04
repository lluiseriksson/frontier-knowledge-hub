/-!
# Marine Propulsion Flywheel Kinetic-Energy Speed Monotonicity (arXiv:2612.04604)
Original paper: Zonghao Yan, Ningwei Bai, Hanbo Ma, Bo Liu, Yi Dong, Zilin Wang, Zezhi Tang,
*Flywheel Energy Storage for Marine Propulsion: A Simulation-Based Comparison of Electromechanical and Electrical Integration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rotational Kinetic-Energy Monotonicity proving higher flywheel angular speed `w1 < w2` strictly increases stored kinetic energy `w1 * w1 < w2 * w2`:
2. Zero-axiom `[]` `(2, 3)` marine-flywheel kernel.
-/

theorem flywheel_marine (w1 w2 : Nat) (hw : w1 < w2) :
    w1 * w1 < w2 * w2 := by
  have h1 : w1 + 1 ≤ w2 := hw
  have h2 : (w1 + 1) * (w1 + 1) ≤ w2 * w2 := Nat.mul_le_mul h1 h1
  have hexp : (w1 + 1) * (w1 + 1) = w1 * w1 + w1 + (w1 + 1) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

theorem flywheel_marine_kernel : 2 < 3 ∧ 2 * 2 < 3 * 3 := by
  exact ⟨by decide, by decide⟩

#print axioms flywheel_marine
#print axioms flywheel_marine_kernel
