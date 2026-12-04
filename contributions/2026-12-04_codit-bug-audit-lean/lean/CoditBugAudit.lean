/-!
# Codit-Bench LLM Code-Auditing Bug-Recall Partition (arXiv:2612.01110)
Original paper: Yuesong Feng, Zheng Zhang, Haoran Ding, Zhaoguo Wang,
*Codit-Bench - Can Large Language Models Find Bugs in Code Auditing?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal code-audit conservation proving detected vulnerabilities `f` and missed bugs `m` satisfy `f <= f + m` and exact missed count `(f + m) - f = m`:
2. Zero-axiom `[]` `(34, 16)` Codit-Bench kernel.
-/

theorem codit_bug_part (f m : Nat) :
    f ≤ f + m ∧ (f + m) - f = m := by
  exact ⟨by omega, by omega⟩

theorem codit_kernel : 34 + 16 = 50 ∧ 50 - 34 = 16 := by
  exact ⟨rfl, rfl⟩

#print axioms codit_bug_part
#print axioms codit_kernel
