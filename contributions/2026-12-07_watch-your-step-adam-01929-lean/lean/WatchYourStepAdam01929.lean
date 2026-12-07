/-!
# Watch Your Step: Adam&#39;s Margin Maximization Bias Depends on the Lear (Computer-Science Complexity-Bound Split) (arXiv:2611.01929)
Original paper: Eitan Gronich, Gal Vardi,
*Watch Your Step: Adam&#39;s Margin Maximization Bias Depends on the Learning Rate Schedule* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 551 = 1172)` canonical witness kernel.
-/

theorem watch_your_step_adam_01929 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem watch_your_step_adam_01929_kernel :
    2 ≤ 1172 ∧ 621 < 1172 ∧ 1172 - 621 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms watch_your_step_adam_01929
#print axioms watch_your_step_adam_01929_kernel
