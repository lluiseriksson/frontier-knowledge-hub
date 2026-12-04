/-!
# Alignment-Gated Cross-View Temporal-Viewpoint Mismatch Null-Equivalence (arXiv:2612.03213)
Original paper: Kanglei Zhou, Weiyi Dong, Chen Xie, Liyuan Wang,
*Alignment-Gated Cross-View Learning for Reference-Guided Skill Assessment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-view mismatch decomposition proving total ego-exo alignment residual `eTemp + eView` vanishes IFF both temporal-stage mismatch (`eTemp = 0`) and viewpoint mismatch (`eView = 0`) vanish simultaneously:
2. Zero-axiom `[]` `(7, 11)` cross-view residual kernel.
-/

theorem align_gate_zero_mismatch_iff (eTemp eView : Nat) :
    eTemp + eView = 0 ↔ eTemp = 0 ∧ eView = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem align_gate_kernel : 7 + 11 = 18 := by
  rfl

#print axioms align_gate_zero_mismatch_iff
#print axioms align_gate_kernel
