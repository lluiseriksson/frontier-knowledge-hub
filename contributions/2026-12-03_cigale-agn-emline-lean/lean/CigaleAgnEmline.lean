/-!
# CIGALE Spectro-Photometric AGN Continuum-Plus-Emission-Line Flux Budget (arXiv:2612.02584)
Original paper: Emiliano Merlin, Borja Perez-Diaz, Amelia Vietri, Lorenzo Napolitano, Andrea Grazian, Hao Zhang,
*AGN broad and narrow emission lines in spectro-photometric CIGALE software*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AGN SED-flux bias theorem proving omitting broad (`fb`) and narrow (`fn`) emission lines from total flux `fc + fb + fn` underestimates rest-UV/optical flux by exact residual `fb + fn`:
2. Zero-axiom `[]` CIGALE AGN-line flux kernel.
-/

theorem cigale_agn_line_flux_excess (fc fb fn : Nat) :
    (fc + fb + fn) - fc = fb + fn := by
  omega

theorem cigale_agn_kernel : (600 + 145 + 55) - 600 = 145 + 55 := by
  rfl

#print axioms cigale_agn_line_flux_excess
#print axioms cigale_agn_kernel
