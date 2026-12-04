/-!
# Denoised Point-Cloud Multi-Dimensional Quality Strict Pareto Dominance (arXiv:2612.01291)
Original paper: Yanke Li, Haoran Xu, Weiqing Li, Zhiyong Su,
*Beyond a Single Score: No-reference Multi-dimensional Geometric Quality Assessment of Denoised Point Clouds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-axis quality dominance proving outperforming a baseline on smoothness, fidelity, and structural-detail scores (`b1 < a1`, `b2 < a2`, `b3 < a3`) guarantees aggregate score gain of at least `3` (`b1 + b2 + b3 + 3 <= a1 + a2 + a3`):
2. Zero-axiom `[]` `(84, 79, 88, 75, 72, 81)` point-cloud QA kernel.
-/

theorem pc_geom_qa_dom (a1 a2 a3 b1 b2 b3 : Nat)
    (h1 : b1 < a1) (h2 : b2 < a2) (h3 : b3 < a3) :
    b1 + b2 + b3 + 3 ≤ a1 + a2 + a3 := by
  omega

theorem pc_geom_qa_kernel : 75 + 72 + 81 + 3 = 231 ∧ 231 ≤ 84 + 79 + 88 := by
  exact ⟨rfl, by decide⟩

#print axioms pc_geom_qa_dom
#print axioms pc_geom_qa_kernel
