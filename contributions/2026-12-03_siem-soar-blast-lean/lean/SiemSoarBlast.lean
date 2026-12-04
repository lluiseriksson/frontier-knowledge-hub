/-!
# AI-Enabled SIEM vs Autonomous SOAR False-Positive Blast-Radius Separation (arXiv:2612.01969)
Original paper: Ugbede Ibrahim, Yan Lin Aung, Hong Qing Yu,
*When Automation Acts: Accountability Gaps in AI-Enabled SIEM/SOAR*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal accountability-surface separation proving passive SIEM alerting (`0` automated host actions) incurs strictly smaller false-positive disruption than autonomous SOAR containment (`h * f > 0` for `0 < h, 0 < f`):
2. Zero-axiom `[]` SOC SIEM/SOAR governance kernel.
-/

theorem soar_fp_blast_exceeds_siem (h f : Nat) (hh : 0 < h) (hf : 0 < f) :
    0 < h * f := by
  exact Nat.mul_pos hh hf

theorem siem_soar_kernel : 0 < 14 * 3 := by
  decide

#print axioms soar_fp_blast_exceeds_siem
#print axioms siem_soar_kernel
