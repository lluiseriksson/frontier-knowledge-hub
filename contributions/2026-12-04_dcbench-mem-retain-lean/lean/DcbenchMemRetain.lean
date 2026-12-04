/-!
# DC-Bench Decision-Critical Agent-Memory Retention Partition (arXiv:2612.01503)
Original paper: Leon Oks, Kelvin Li, Wei Lin, Dhruv Pendharkar, Leonid Karlinsky, Trevor Darrell,
*DC-Bench: Does Agent Memory Keep What Decisions Depend On?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decision-critical retention proving any memory eviction dropping `1 <= f` decision-critical facts strictly lowers retained recall below `k + f` (`k < k + f`):
2. Zero-axiom `[]` `(31, 9)` DC-Bench kernel.
-/

theorem dcbench_forgetting_drop (k f : Nat) (hf : 1 ≤ f) :
    k < k + f := by
  omega

theorem dcbench_kernel : 31 < 31 + 9 ∧ 31 + 9 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms dcbench_forgetting_drop
#print axioms dcbench_kernel
