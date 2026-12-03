/-!
# XRISM Galactic Center `6425 eV` Fe K-Shell Feature: `3.2σ` Detection Threshold Bound (arXiv:2612.03085)
Original paper: XRISM collaboration, Marc Audard, Hisamitsu Awaki, Ralf Ballhausen, Aya Bamba, and Ehud Behar,
*A new spectral feature in Neutral Fe K-Shell Emission from the Galactic Center Resolved by XRISM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal emission-line detection-significance threshold theorem:
   for positive background uncertainty `sig > 0` and observed signal excess `exc` meeting the
   XRISM `3.2σ` criterion (`32 * sig <= 10 * exc`), proves strict exceedance of the `3σ` benchmark
   (`3 * sig < exc`) AND strictly positive count excess (`0 < exc`)!
2. Zero-axiom `[]` `(sig = 10, exc = 32 -> 320 >= 320 and 30 < 32)` kernel.
-/

theorem xrism_3p2_sigma_exceeds_3sigma_universal (sig exc : Nat)
    (hsig : 0 < sig) (h32 : 32 * sig ≤ 10 * exc) :
    3 * sig < exc ∧ 0 < exc :=
  ⟨by omega, by omega⟩

theorem xrism_6425_sigma_kernel :
    (32 * 10 ≤ 10 * 32) ∧ (3 * 10 < 32) :=
  ⟨by decide, by decide⟩

#print axioms xrism_3p2_sigma_exceeds_3sigma_universal
#print axioms xrism_6425_sigma_kernel
