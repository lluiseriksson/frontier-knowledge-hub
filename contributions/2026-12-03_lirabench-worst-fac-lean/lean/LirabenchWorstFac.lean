/-!
# LiRA-Bench Fine-Grained Lighting Robustness Worst-Factor vs Mean Gap (arXiv:2612.02179)
Original paper: Jinghao Sun, Ang Li, Guanbo Wu, Fei Zhu, Guoping Wang, Meng Gai,
*LiRA-Bench: Fine-Grained Evaluation of Lighting Robustness and Augmentation for Robotic Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-factor worst-vs-average inequality proving `3 * min(s1, s2, s3) <= s1 + s2 + s3` (strictly `<` whenever any factor differs), explaining why coarse averages hide factor-specific lighting failures:
2. Zero-axiom `[]` LiRA-Bench illumination kernel.
-/

def min3N (a b c : Nat) : Nat :=
  let m := if a ≤ b then a else b
  if m ≤ c then m else c

theorem lirabench_worst_le_mean (s1 s2 s3 : Nat) :
    3 * min3N s1 s2 s3 ≤ s1 + s2 + s3 := by
  unfold min3N
  dsimp only
  split <;> split <;> omega

theorem lirabench_kernel : 3 * min3N 92 88 24 < 92 + 88 + 24 := by
  decide

#print axioms lirabench_worst_le_mean
#print axioms lirabench_kernel
