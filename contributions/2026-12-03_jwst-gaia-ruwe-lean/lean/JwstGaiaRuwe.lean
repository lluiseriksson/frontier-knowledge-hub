/-!
# JWST–Gaia Cold Giant Companion Search: Exact `RUWE > 1.4` Astrometric Flag (arXiv:2612.02752)
Original paper: J. Wehrung-Montpezat, A.-M. Lagrange, A. Boccaletti, S. N. Raymond, P. Rubini, and F. Kiefer,
*A JWST-Gaia Search for Cold Giants in Hot Rocks and Rocky Worlds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gaia `RUWE > 1.4` squared-threshold monotonicity theorem (`RUWE² = chi2 / dof > 49/25`):
   proves that whenever `49 * dof < 25 * chi2` (`RUWE > 1.4`) and companion perturbation raises
   astrometric chi-squared `chi2 < chi2'`, the companion flag remains strictly triggered (`49 * dof < 25 * chi2'`)
   AND strictly exceeds the `RUWE = 1` single-star expectation (`dof < chi2`)!
2. Zero-axiom `[]` `(dof = 25, chi2 = 50 -> 49*25 = 1225 < 1250 = 25*50 -> RUWE > 1.4)` kernel.
-/

theorem gaia_ruwe_1p4_companion_flag_universal (dof chi2 chi2p : Nat)
    (hflag : 49 * dof < 25 * chi2) (hup : chi2 < chi2p) :
    49 * dof < 25 * chi2p ∧ dof < chi2 :=
  ⟨by omega, by omega⟩

theorem jwst_gaia_ruwe_kernel :
    (49 * 25 < 25 * 50) ∧ ¬(49 * 25 < 25 * 49) :=
  ⟨by decide, by decide⟩

#print axioms gaia_ruwe_1p4_companion_flag_universal
#print axioms jwst_gaia_ruwe_kernel
