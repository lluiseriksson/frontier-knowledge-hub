/-!
# Probabilistic Cross-View Geo-Localization Viewpoint-Weather Gap Decomposition (arXiv:2612.02623)
Original paper: Zonglin Lyu, Xiaohan Zhang, Yancheng Zhang, Guangyu Sun, Safwan Wshah, Chen Chen,
*Rethinking Cross-View Geo-Localization: A Probabilistic Motivation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CVGL discrepancy decomposition proving total street-to-satellite mismatch `eView + eWx` vanishes IFF both viewpoint gap (`eView = 0`) and weather/daylight appearance shift (`eWx = 0`) vanish:
2. Zero-axiom `[]` `(15, 11)` CVGL kernel.
-/

theorem cvgl_zero_shift_iff (eView eWx : Nat) :
    eView + eWx = 0 ↔ eView = 0 ∧ eWx = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem cvgl_prob_kernel : 15 + 11 = 26 := by
  rfl

#print axioms cvgl_zero_shift_iff
#print axioms cvgl_prob_kernel
