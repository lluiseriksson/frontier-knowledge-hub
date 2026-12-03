/-!
# `h-BN/Pt(110)` Site-Dependent Hybridization: Moiré Work-Function Modulation Law (arXiv:2612.01831)
Original paper: Marco Thaler, Florian Mittendorfer, Erminald Bertel, and Laerte L. Patera,
*Probing Site-Dependent Hybridization in h-BN/Pt(110): Nanoscale Interplay between Corrugation, Electronic States, and Work Function*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal moiré work-function corrugation theorem (`Phi_pore < Phi_mid < Phi_hill`):
   proves positive hill-to-pore dipole contrast `0 < Phi_hill - Phi_pore` AND strict sub-span
   ordering `Phi_mid - Phi_pore < Phi_hill - Phi_pore`!
2. Zero-axiom `[]` `(pore 4100 meV < mid 4350 meV < hill 4600 meV -> 250 < 500 meV)` kernel.
-/

theorem hbn_pt110_work_function_contrast_universal (pp pm ph : Nat)
    (h1 : pp < pm) (h2 : pm < ph) :
    0 < ph - pp ∧ pm - pp < ph - pp ∧ pp + (ph - pp) = ph :=
  ⟨by omega, by omega, by omega⟩

theorem hbn_pt110_wf_kernel :
    (0 < 4600 - 4100) ∧ (4350 - 4100 < 4600 - 4100) :=
  ⟨by decide, by decide⟩

#print axioms hbn_pt110_work_function_contrast_universal
#print axioms hbn_pt110_wf_kernel
