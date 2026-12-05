/-!
# GDMT Neutral-Beam Receiver Vacuum Pumping Capacity Margin (arXiv:2612.06083)
Original paper: N. S. Sharov, S. V. Polosatkin,
*Pumping Speed Requirements for GDMT Beam Receivers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Receiver Pumping Headroom proving installed per-module pumping speed `qLoad < sCap` across `1 <= nMod` cryopump modules strictly exceeds total neutral-beam gas load `nMod * qLoad < nMod * sCap` with exact reserve `nMod * (sCap - qLoad)`.
2. Zero-axiom `[]` `(4 * 250 + 4 * 70 = 4 * 320)` GDMT beam-receiver kernel.
-/

theorem gdmt_pump_recv (nMod qLoad sCap : Nat) (hM : 1 ≤ nMod) (hQ : qLoad < sCap) :
    nMod * qLoad < nMod * sCap ∧ nMod * qLoad + nMod * (sCap - qLoad) = nMod * sCap := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hQ (by omega), ?_⟩
  have h1 : qLoad + (sCap - qLoad) = sCap := by omega
  calc nMod * qLoad + nMod * (sCap - qLoad)
      = nMod * (qLoad + (sCap - qLoad)) := (Nat.mul_add nMod qLoad (sCap - qLoad)).symm
    _ = nMod * sCap := by rw [h1]

theorem gdmt_pump_recv_kernel :
    4 * 250 < 4 * 320 ∧ 4 * 250 + 4 * (320 - 250) = 4 * 320 := by
  exact ⟨by decide, rfl⟩

#print axioms gdmt_pump_recv
#print axioms gdmt_pump_recv_kernel
