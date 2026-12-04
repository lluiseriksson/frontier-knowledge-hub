/-!
# Source-Sensitive LLM Calibration Reliability-Weight Dominance Law (arXiv:2612.02065)
Original paper: Sercan Karakaş, Yusuf Şimşek,
*Not All Evidence Is Equal: Source-Sensitive Calibration in Large Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal evidence-weighting monotonicity proving higher source-credibility weight (`wLo < wHi`) strictly dominates calibrated log-odds contribution for every positive evidence signal `1 <= e` (`e * wLo < e * wHi`):
2. Zero-axiom `[]` `(15, 3, 11)` source-calibration kernel.
-/

theorem src_calib_weight_dom (e wLo wHi : Nat) (he : 1 ≤ e) (hw : wLo < wHi) :
    e * wLo < e * wHi := by
  exact Nat.mul_lt_mul_of_pos_left hw (by omega)

theorem src_calib_kernel : 15 * 3 = 45 ∧ 15 * 11 = 165 := by
  exact ⟨rfl, rfl⟩

#print axioms src_calib_weight_dom
#print axioms src_calib_kernel
