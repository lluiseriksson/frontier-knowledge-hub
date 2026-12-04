/-!
# OpenWD White-Dwarf Atmosphere Model-Grid Refinement Scaling (arXiv:2612.00134)
Original paper: Kareem El-Badry, Cheyanne Shariat, Geoffrey Mo, Lisa Blomberg, Natsuko Yamaguchi, Joe Smith,
*OpenWD: An open-source code for white dwarf atmospheres and model spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal atmosphere-grid cardinality monotonicity proving refining effective-temperature grid nodes (`nT1 < nT2`) at positive surface-gravity depth `1 <= nG` strictly expands total synthetic-spectrum grid size (`nT1 * nG < nT2 * nG`):
2. Zero-axiom `[]` `(15, 40, 80)` OpenWD kernel.
-/

theorem openwd_grid_refine (nT1 nT2 nG : Nat) (ht : nT1 < nT2) (hg : 1 ≤ nG) :
    nT1 * nG < nT2 * nG := by
  exact Nat.mul_lt_mul_of_pos_right ht (by omega)

theorem openwd_grid_kernel : 40 * 15 = 600 ∧ 80 * 15 = 1200 := by
  exact ⟨rfl, rfl⟩

#print axioms openwd_grid_refine
#print axioms openwd_grid_kernel
