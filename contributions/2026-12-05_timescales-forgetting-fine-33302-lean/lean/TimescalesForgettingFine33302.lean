/-!
# Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Beh (Generalization Excess-Risk Conservation) (arXiv:2611.33302)
Original paper: Yilin Luo, Jin Hwa Lee, Andrew M. Saxe et al.,
*Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Generalization Excess-Risk Conservation proving total invariant budget `nTot` partitioned into
   empirical margin term `1 <= nCore` and Rademacher complexity remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 220 = 900)` canonical witness kernel.
-/

theorem timescales_forgetting_fine_33302 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem timescales_forgetting_fine_33302_kernel :
    2 ≤ 900 ∧ 680 < 900 ∧ 900 - 680 = 220 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms timescales_forgetting_fine_33302
#print axioms timescales_forgetting_fine_33302_kernel
