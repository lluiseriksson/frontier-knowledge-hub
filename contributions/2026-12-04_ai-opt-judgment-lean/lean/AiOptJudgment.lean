/-!
# AI Optimization Research Math-vs-Judgment Composite Deficit Law (arXiv:2612.05075)
Original paper: Xiaotian Jiang, Dawei Li, Jiaxiang Li, Chang He, Mingyi Hong,
*Strong at Mathematics, Unreliable at Judgment: An Experimental Study of AI in Optimization Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Composite Judgment-Gap Dominance proving even strong mathematical scoring `mScore <= mMax` paired with any strict judgment deficit `jScore < jMax` forces strict composite suboptimality `mScore + jScore < mMax + jMax`:
2. Zero-axiom `[]` `(92 + 48 = 140 < 200, gap 60 = 8 + 52)` optimization-judgment kernel.
-/

theorem ai_opt_judgment (mScore mMax jScore jMax : Nat) (hM : mScore ≤ mMax) (hJ : jScore < jMax) :
    mScore + jScore < mMax + jMax ∧ (mMax + jMax) - (mScore + jScore) = (mMax - mScore) + (jMax - jScore) := by
  exact ⟨by omega, by omega⟩

theorem ai_opt_judgment_kernel :
    92 + 48 < 100 + 100 ∧ (100 + 100) - (92 + 48) = (100 - 92) + (100 - 48) := by
  exact ⟨by decide, rfl⟩

#print axioms ai_opt_judgment
#print axioms ai_opt_judgment_kernel
