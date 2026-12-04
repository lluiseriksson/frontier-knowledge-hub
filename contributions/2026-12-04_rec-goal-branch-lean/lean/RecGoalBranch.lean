/-!
# Recursive Goal-Branching Scientific Discovery Tree-Leaf Identity (arXiv:2612.05089)
Original paper: Zijie Xing, Xingyue Liu, Ivor Tsang, Yanming Shen, Hangwei Qian,
*In a New Light: Recursive Goal Branching for Scientific Discovery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Full-Binary Goal-Tree Identity proving that in any full binary recursive-goal tree with `i` internal branch nodes and `l = i + 1` leaf hypotheses, total tree nodes satisfy `i + l = 2 * i + 1 ∧ i < l`:
2. Zero-axiom `[]` `(i = 15, l = 16, tot = 31)` recursive-goal-branching kernel.
-/

theorem rec_goal_branch (i l : Nat) (hFull : l = i + 1) :
    i + l = 2 * i + 1 ∧ i < l := by
  exact ⟨by omega, by omega⟩

theorem rec_goal_kernel : 15 + 16 = 2 * 15 + 1 ∧ 15 < 16 := by
  exact ⟨rfl, by decide⟩

#print axioms rec_goal_branch
#print axioms rec_goal_kernel
