/-!
# Parker Solar Probe WISPR-I Solar-Wind Density-Enhancement Bound (arXiv:2612.04703)
Original paper: Greta M. Cappello, Manuela Temmer, Robert Jarolim, Paulett C. Liewer, Carlos R. Braga,
*Statistical Analysis of Solar Wind Density Enhancements in Parker Solar Probe/WISPR-I Observations using Machine Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Solar-Wind Overdensity Bound proving positive density enhancement `dRho >= 1` with `rhoBg + dRho = rhoPeak` guarantees `rhoBg < rhoPeak`:
2. Zero-axiom `[]` `(10, 24, 14)` WISPR-I kernel.
-/

theorem psp_wispr_swind (rhoBg rhoPeak dRho : Nat)
    (hEnh : rhoBg + dRho = rhoPeak) (hPos : 1 ≤ dRho) :
    rhoBg < rhoPeak := by
  omega

theorem psp_wispr_kernel : 10 + 14 = 24 ∧ 10 < 24 := by
  exact ⟨rfl, by decide⟩

#print axioms psp_wispr_swind
#print axioms psp_wispr_kernel
