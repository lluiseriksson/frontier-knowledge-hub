/-!
# MuddleBench Ambiguity-by-Completeness 2x2 Quadrant Partition Conservation (arXiv:2612.05041)
Original paper: Beiduo Chen, Muxi Chen, Wenyu Jiang, Jianhuan Zhuo, Tianwen Jiang, Qiuyong Xiao, Jihong Zhang, Barbara Plank,
*MuddleBench: Benchmarking LLM Agents Across Surface Ambiguity and Information Completeness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Evaluation-Matrix Marginal Identity proving row-sum marginals `(q11 + q12) + (q21 + q22)` equal column-sum marginals `(q11 + q21) + (q12 + q22)`:
2. Zero-axiom `[]` `(40, 60, 30, 70)` MuddleBench 2x2 kernel.
-/

theorem muddlebench_amb (q11 q12 q21 q22 : Nat) :
    (q11 + q12) + (q21 + q22) = (q11 + q21) + (q12 + q22) := by
  omega

theorem muddlebench_kernel : (40 + 60) + (30 + 70) = (40 + 30) + (60 + 70) := by
  rfl

#print axioms muddlebench_amb
#print axioms muddlebench_kernel
