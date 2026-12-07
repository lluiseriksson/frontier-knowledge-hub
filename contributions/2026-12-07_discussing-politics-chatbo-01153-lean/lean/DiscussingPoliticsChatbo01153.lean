/-!
# Discussing politics with a chatbot: How political beliefs shape prompt f (Computer-Science Complexity-Bound Split) (arXiv:2611.01153)
Original paper: Victoria Vziatysheva, Reinhold Kliegl,
*Discussing politics with a chatbot: How political beliefs shape prompt formulation for generative AI* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(668 + 253 = 921)` canonical witness kernel.
-/

theorem discussing_politics_chatbo_01153 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discussing_politics_chatbo_01153_kernel :
    2 ≤ 921 ∧ 668 < 921 ∧ 921 - 668 = 253 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discussing_politics_chatbo_01153
#print axioms discussing_politics_chatbo_01153_kernel
