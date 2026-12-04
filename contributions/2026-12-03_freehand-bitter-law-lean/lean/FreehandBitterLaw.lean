/-!
# Freehand Agent-Harness Bitter-Lesson Scaling Crossover Bound (arXiv:2612.02442)
Original paper: Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu,
*Freehand: The Bitter Lesson Comes to Agent Harnesses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear-vs-capped crossover theorem proving any strictly positive scaling slope (`0 < a`) eventually overtakes any fixed hand-engineered harness ceiling `cap` at scale `s = cap + 1` (`cap < a * (cap + 1)`):
2. Zero-axiom `[]` harness-crossover kernel.
-/

theorem bitter_lesson_crossover (a cap : Nat) (ha : 0 < a) :
    cap < a * (cap + 1) := by
  have h1 : 1 * (cap + 1) ≤ a * (cap + 1) := Nat.mul_le_mul_right (cap + 1) ha
  omega

theorem freehand_kernel : 80 < 12 * 7 := by
  decide

#print axioms bitter_lesson_crossover
#print axioms freehand_kernel
