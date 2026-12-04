/-!
# VisionCreator-S1 Skill-GRPO Exact Zero-Sum Group-Advantage Centering (arXiv:2612.01112)
Original paper: Jinxiang Lai, Wenzhe Zhao, Hualei Zhang, Zexin Lu, Jian Liu, Jie Zhang,
*VisionCreator-S1: Evolving Visual-Generation Agents via Skill-GRPO Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-rollout GRPO centering conservation proving exact integer-scaled group-relative advantages `(4 * r1 - S) + (4 * r2 - S) + (4 * r3 - S) + (4 * r4 - S) = 0` where `S = r1 + r2 + r3 + r4`:
2. Zero-axiom `[]` `(10, 14, 18, 22)` VisionCreator-S1 kernel.
-/

theorem visioncreator_grpo_zerosum (r1 r2 r3 r4 : Int) :
    (4 * r1 - (r1 + r2 + r3 + r4)) + (4 * r2 - (r1 + r2 + r3 + r4)) +
    (4 * r3 - (r1 + r2 + r3 + r4)) + (4 * r4 - (r1 + r2 + r3 + r4)) = 0 := by
  omega

theorem visioncreator_kernel : ((4 : Int) * 10 - 64) + (4 * 14 - 64) + (4 * 18 - 64) + (4 * 22 - 64) = 0 := by
  rfl

#print axioms visioncreator_grpo_zerosum
#print axioms visioncreator_kernel
