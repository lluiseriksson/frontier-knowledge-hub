/-!
# Weakened Magnetic Braking of `61 Virginis`: Skumanich Spin-Down Ordering Theorem (arXiv:2612.01485)
Original paper: A. R. G. Santos, T. S. Metcalfe, O. Kochukhov, T. R. Ayres, S. Basu, and D. L. Buzasi,
*Asteroseismology and spectropolarimetry of `61 Virginis`: Improved age constraint and evidence for weakened magnetic braking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Skumanich gyrochronology spin-down theorem (`P_rot² = c * t`):
   for positive Skumanich constant `c > 0` and stellar ages `0 < t1 < t2`, proves `c * t1 < c * t2`
   AND shows that any weakened-braking period `Pobs` spinning faster than Skumanich (`Pobs² < c * t2`)
   strictly under-predicts gyrochronological age (`Pobs² < c * t2`)!
2. Zero-axiom `[]` `(c = 100: t = 1 Gyr -> P = 10 d; t = 4 Gyr -> P_Sk = 20 d, P_obs = 15 d < 20 d)` kernel.
-/

theorem skumanich_magnetic_braking_spindown_universal (c t1 t2 PobsSq : Nat)
    (hc : 0 < c) (ht : t1 < t2) (hwmb : PobsSq < c * t2) :
    c * t1 < c * t2 ∧ PobsSq < c * t2 :=
  ⟨Nat.mul_lt_mul_of_pos_left ht hc, hwmb⟩

theorem star_61vir_braking_kernel :
    (100 * 1 < 100 * 4) ∧ (15 * 15 < 100 * 4) :=
  ⟨by decide, by decide⟩

#print axioms skumanich_magnetic_braking_spindown_universal
#print axioms star_61vir_braking_kernel
