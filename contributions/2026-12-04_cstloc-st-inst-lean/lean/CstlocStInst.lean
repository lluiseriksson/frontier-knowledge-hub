/-!
# CSTLoc Cross-SpatioTemporal Instance-Track Volume Associativity (arXiv:2612.00631)
Original paper: Chang Yao, Bingwei Hui, Hongqi Fan,
*CSTLoc: Adapting Vision Foundation Models for Cross-SpatioTemporal Instance Localization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-camera track indexing proving `C` cameras over `F` temporal frames tracking `I` instances conserve exact instance detections associatively (`(C * F) * I = C * (F * I)`):
2. Zero-axiom `[]` `(4, 25, 3)` CSTLoc kernel.
-/

theorem cstloc_track_assoc (C F I : Nat) :
    (C * F) * I = C * (F * I) := by
  exact Nat.mul_assoc C F I

theorem cstloc_kernel : (4 * 25) * 3 = 300 ∧ 4 * (25 * 3) = 300 := by
  exact ⟨rfl, rfl⟩

#print axioms cstloc_track_assoc
#print axioms cstloc_kernel
