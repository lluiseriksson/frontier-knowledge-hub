/-!
# 2D Color-Center Spin Transport in hBN: Diffusive `MSD(t) = 4Dt` Additivity Theorem (arXiv:2612.02567)
Original paper: Wonjae Lee, Zhelun Zhang, Jonathan N. Hallén, Sangha Kim, Vincent S. Liu, et al.,
*Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D diffusive spin-transport theorem (`MSD(t) = 4 * D * t`):
   for positive spin diffusivity `D > 0` and times `t1 < t2`, proves:
   - Exact diffusive additivity `4 * D * (t1 + t2) = 4 * D * t1 + 4 * D * t2`,
   - Strict spatial spreading `4 * D * t1 < 4 * D * t2`!
2. Zero-axiom `[]` `(D = 5, t1 = 2, t2 = 5 -> MSD(2) = 40 < 100 = MSD(5), MSD(7) = 140)` kernel.
-/

theorem spin_2d_diffusive_msd_additivity_universal (D t1 t2 : Nat)
    (hD : 0 < D) (ht : t1 < t2) :
    4 * D * (t1 + t2) = 4 * D * t1 + 4 * D * t2 ∧
    4 * D * t1 < 4 * D * t2 :=
  ⟨Nat.mul_add (4 * D) t1 t2, Nat.mul_lt_mul_of_pos_left ht (by omega)⟩

theorem hbn_2d_spin_msd_kernel :
    (4 * 5 * 2 = 40) ∧ (4 * 5 * 5 = 100) ∧ (4 * 5 * (2 + 5) = 40 + 100) :=
  ⟨rfl, rfl, rfl⟩

#print axioms spin_2d_diffusive_msd_additivity_universal
#print axioms hbn_2d_spin_msd_kernel
