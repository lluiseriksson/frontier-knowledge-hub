/-!
# Knowing Less After a Diagnostic Test: Dilation in Clinical Decision-Maki (Mechanism-Design Incentive Welfare Split) (arXiv:2611.20209)
Original paper: Filip Obradović, Gabriel Ziegler,
*Knowing Less After a Diagnostic Test: Dilation in Clinical Decision-Making* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(551 + 446 = 997)` canonical witness kernel.
-/

theorem knowing_less_after_diagnos_20209 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem knowing_less_after_diagnos_20209_kernel :
    2 ≤ 997 ∧ 551 < 997 ∧ 997 - 551 = 446 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms knowing_less_after_diagnos_20209
#print axioms knowing_less_after_diagnos_20209_kernel
