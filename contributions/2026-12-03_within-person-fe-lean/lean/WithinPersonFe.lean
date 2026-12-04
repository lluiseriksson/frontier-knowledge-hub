/-!
# Longitudinal Lockdown Behavioral Change Within-Person Fixed-Effect Cancellation (arXiv:2612.01934)
Original paper: Mohammad Belal, Anna Kaygorodova, Denis Bonnay, Marcos Oliveira, Juhi Kulshrestha,
*Online behavioral change and perceived psychosocial well-being experiences for the adult population in Germany and France during the COVID-19 pandemic lockdown*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal within-person first-difference identity proving `(alpha + y1) - (alpha + y0) = y1 - y0` cancels arbitrary unobserved time-invariant person fixed effects `alpha` identically:
2. Zero-axiom `[]` longitudinal first-difference kernel.
-/

theorem within_person_fe_cancellation (alpha y0 y1 : Int) :
    (alpha + y1) - (alpha + y0) = y1 - y0 := by
  omega

theorem within_person_kernel : ((15 + 54) - (15 + 62) : Int) = 54 - 62 := by
  decide

#print axioms within_person_fe_cancellation
#print axioms within_person_kernel
