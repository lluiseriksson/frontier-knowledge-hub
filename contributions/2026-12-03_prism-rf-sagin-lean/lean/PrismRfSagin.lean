/-!
# PRISM-RF Bounded Phase-Residual Symmetric Envelope Equivalence (arXiv:2612.01621)
Original paper: Zhihan Zeng, Kaihe Wang, Zhongpei Zhang, Tomoaki Ohtsuki, Guan Gui,
*PRISM-RF: Cross-Domain RF Fingerprinting With Bounded Phase-Residual Interaction Toward Emitter Attribution in SAGIN*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bounded-residual equivalence proving a cross-domain RF phase residual `r : Int` lies inside symmetric bound `-B <= r <= B` IFF both nonnegativity margins hold (`0 <= r + B /\ 0 <= B - r`):
2. Zero-axiom `[]` `(B = 15, r = -9)` PRISM-RF kernel.
-/

theorem prism_rf_bounded_residual_iff (r B : Int) :
    (-B ≤ r ∧ r ≤ B) ↔ (0 ≤ r + B ∧ 0 ≤ B - r) := by
  exact ⟨fun ⟨h1, h2⟩ => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => ⟨by omega, by omega⟩⟩

theorem prism_rf_kernel : ((-9) + 15 : Int) = 6 ∧ (15 - (-9) : Int) = 24 := by
  exact ⟨rfl, rfl⟩

#print axioms prism_rf_bounded_residual_iff
#print axioms prism_rf_kernel
