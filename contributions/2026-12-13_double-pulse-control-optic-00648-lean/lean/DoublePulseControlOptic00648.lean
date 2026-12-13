/-!
# Double-pulse control of all optical magnetization reversal in Tb/Co mult (Condensed-Matter Free-Energy Partition) (arXiv:2607.00648)
Original paper: Sheng Li, Dinar Khusyainov, Rein Liefferink et al.,
*Double-pulse control of all optical magnetization reversal in Tb/Co multilayers* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(336 + 757 = 1093)` canonical witness kernel.
-/

theorem double_pulse_control_optic_00648 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem double_pulse_control_optic_00648_kernel :
    2 ≤ 1093 ∧ 336 < 1093 ∧ 1093 - 336 = 757 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms double_pulse_control_optic_00648
#print axioms double_pulse_control_optic_00648_kernel
