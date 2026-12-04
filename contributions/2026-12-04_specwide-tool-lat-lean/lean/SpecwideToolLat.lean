/-!
# Speculate-Wide Lossless Parallel Tool-Execution Latency Dominance (arXiv:2612.00940)
Original paper: Zihe Song, Wenting Zhao, Ye Liu, Yuanjie Zhu, Weizhi Zhang, Liangwei Yang,
*Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speculative-parallelism speedup proving dispatching two positive-latency tool calls (`1 <= t1`, `1 <= t2`) in parallel completes strictly faster than sequential execution (`max t1 t2 < t1 + t2`):
2. Zero-axiom `[]` `(7, 11)` Speculate-Wide kernel.
-/

theorem specwide_par_dom (t1 t2 : Nat) (h1 : 1 ≤ t1) (h2 : 1 ≤ t2) :
    max t1 t2 < t1 + t2 := by
  omega

theorem specwide_kernel : max 7 11 = 11 ∧ 7 + 11 = 18 := by
  exact ⟨rfl, rfl⟩

#print axioms specwide_par_dom
#print axioms specwide_kernel
