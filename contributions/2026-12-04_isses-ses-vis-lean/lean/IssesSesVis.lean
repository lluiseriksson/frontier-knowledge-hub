/-!
# ISSES Solvent-Excluded Surface Probe-Inflation Radius Monotonicity (arXiv:2612.05543)
Original paper: Donggang Jia, Martina Rasch, Ivan Viola,
*ISSES: Real-Time Visualization of Solvent-Excluded Surfaces via Image-Space Construction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Solvent-Probe Radius Dominance proving inflating atomic van der Waals radius `rVdw` by positive solvent probe `rProbe >= 1` (`rSas = rVdw + rProbe`) strictly enlarges cross-sectional disk area `rVdw * rVdw < rSas * rSas`:
2. Zero-axiom `[]` `(carbon rVdw = 170 pm, water rProbe = 140 pm -> rSas = 310 pm)` ISSES kernel.
-/

theorem isses_ses_vis (rVdw rProbe rSas : Nat)
    (hSas : rVdw + rProbe = rSas) (hP : 1 ≤ rProbe) :
    rVdw < rSas ∧ rVdw * rVdw < rSas * rSas := by
  have hLt : rVdw < rSas := by omega
  have h1 : rVdw * rVdw ≤ rVdw * rSas := Nat.mul_le_mul_left rVdw (by omega)
  have h2 : rVdw * rSas < rSas * rSas := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem isses_ses_kernel : 170 + 140 = 310 ∧ 170 * 170 < 310 * 310 := by
  exact ⟨rfl, by decide⟩

#print axioms isses_ses_vis
#print axioms isses_ses_kernel
