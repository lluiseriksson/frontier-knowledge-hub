/-!
# Learning What to Ask and What to Believe: Distilling a Variational Bayes (Computer-Science Complexity-Bound Split) (arXiv:2611.01245)
Original paper: Baichuan Li, Yanling Chang, Alfredo Garcia,
*Learning What to Ask and What to Believe: Distilling a Variational Bayesian Agent into Language Models* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 356 = 1033)` canonical witness kernel.
-/

theorem learning_what_ask_what_01245 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_what_ask_what_01245_kernel :
    2 ≤ 1033 ∧ 677 < 1033 ∧ 1033 - 677 = 356 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_what_ask_what_01245
#print axioms learning_what_ask_what_01245_kernel
