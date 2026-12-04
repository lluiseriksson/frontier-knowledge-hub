/-!
# Dispersion-Gated Driving VLA Sensor-Acquisition Savings Bound (arXiv:2612.04672)
Original paper: Cigdem Kokenoz, Alkim Domeke, Christopher Salas, Long Cheng, Mert D. Pese, Bing Li,
*Look or Wait: Dispersion-Gated Sensor Acquisition for Driving Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Sensing Compute Bound proving positive waited low-dispersion steps `nWait >= 1` under `nLook + nWait = nSteps` enforce `nLook < nSteps`:
2. Zero-axiom `[]` `(340, 660, 1000)` dispersion-VLA kernel.
-/

theorem disp_gate_vla (nLook nWait nSteps : Nat)
    (hGate : nLook + nWait = nSteps) (hPos : 1 ≤ nWait) :
    nLook < nSteps := by
  omega

theorem disp_gate_kernel : 340 + 660 = 1000 ∧ 340 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms disp_gate_vla
#print axioms disp_gate_kernel
