/-!
# Near-Field XL-MIMO Visibility-Region Antenna-Selection RF-Chain Savings (arXiv:2612.05051)
Original paper: Gabriel Selorm Kobla Awumee, Seraphin F. Kimaryo, Thuan Van Le, Kyungchun Lee,
*Joint Antenna Selection and Digital Beamforming for Near-Field XL-MIMO: Visibility-Region-Guided Optimization and Graph Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Visibility-Region RF-Power Savings proving selecting `nAct` visible-region antennas while deactivating `nOff >= 1` shadowed antennas (`nAct + nOff = nTot`) strictly cuts RF-chain power `nAct * pRf < nTot * pRf` for `pRf >= 1`:
2. Zero-axiom `[]` `(nAct = 64, nOff = 192, nTot = 256, pRf = 5)` XL-MIMO kernel.
-/

theorem xlmimo_vis_ant (nAct nOff nTot pRf : Nat)
    (hPart : nAct + nOff = nTot) (hOff : 1 ≤ nOff) (hP : 1 ≤ pRf) :
    nAct < nTot ∧ nAct * pRf < nTot * pRf := by
  have hLt : nAct < nTot := by omega
  have hMul : nAct * pRf < nTot * pRf := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem xlmimo_kernel : 64 + 192 = 256 ∧ 64 * 5 < 256 * 5 := by
  exact ⟨rfl, by decide⟩

#print axioms xlmimo_vis_ant
#print axioms xlmimo_kernel
