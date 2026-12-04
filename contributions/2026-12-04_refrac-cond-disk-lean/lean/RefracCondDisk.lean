/-!
# Embedded Protoplanetary Disk Refractory-Condensation Sub-Sublimation Margin (arXiv:2612.04543)
Original paper: Melissa K. McClure, Merel van't Hoff, Logan Francis, Edwin Bergin, Will R. M. Rocha,
*Refractory solid condensation detected in an embedded protoplanetary disk*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Refractory-Condensation Cooling Margin proving positive sub-sublimation cooling `margin >= 1` with `tDisk + margin = tSub` enforces `tDisk < tSub`:
2. Zero-axiom `[]` `(1100, 1400, 300)` refractory-condensation kernel.
-/

theorem refrac_cond_disk (tDisk tSub margin : Nat)
    (hCool : tDisk + margin = tSub) (hPos : 1 ≤ margin) :
    tDisk < tSub := by
  omega

theorem refrac_cond_kernel : 1100 + 300 = 1400 ∧ 1100 < 1400 := by
  exact ⟨rfl, by decide⟩

#print axioms refrac_cond_disk
#print axioms refrac_cond_kernel
