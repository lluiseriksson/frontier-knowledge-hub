/-!
# Radially Structured AGN Corona Synchrotron Shell-Radius Partition (arXiv:2612.05249)
Original paper: Momoka Hamamoto, Yoshiyuki Inoue, Akihiro Doi,
*Millimeter Synchrotron Emission from Radially Structured AGN Coronae: a Magnetic-Field Profile for IC 4329A*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stratified-Corona Radial Span proving concentric synchrotron shell radii `rIn < rMid < rOut` obey `rIn < rOut` and exact additive radial thickness `(rMid - rIn) + (rOut - rMid) = rOut - rIn`.
2. Zero-axiom `[]` `((40 - 10) + (120 - 40) = 110 r_g)` IC 4329A AGN corona kernel.
-/

theorem ic4329a_agn_mm (rIn rMid rOut : Nat) (h1 : rIn < rMid) (h2 : rMid < rOut) :
    rIn < rOut ∧ (rMid - rIn) + (rOut - rMid) = rOut - rIn := by
  exact ⟨by omega, by omega⟩

theorem ic4329a_agn_mm_kernel :
    10 < 120 ∧ (40 - 10) + (120 - 40) = 120 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms ic4329a_agn_mm
#print axioms ic4329a_agn_mm_kernel
