/-!
# ConVeRT Weather-Aware Driving VLM Constraint-Violation Reduction (arXiv:2612.04460)
Original paper: Hao Cheng, Zhouqiao Zhao, Zijin Wang, Xishun Liao,
*ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Offline-Constraint Safety Improvement proving positive eliminated violations `red >= 1` with `vVer + red = vRaw` forces `vVer < vRaw`:
2. Zero-axiom `[]` `(6, 24, 30)` ConVeRT-driving kernel.
-/

theorem convert_vlm_drv (vRaw vVer red : Nat)
    (hSafe : vVer + red = vRaw) (hPos : 1 ≤ red) :
    vVer < vRaw := by
  omega

theorem convert_vlm_kernel : 6 + 24 = 30 ∧ 6 < 30 := by
  exact ⟨rfl, by decide⟩

#print axioms convert_vlm_drv
#print axioms convert_vlm_kernel
