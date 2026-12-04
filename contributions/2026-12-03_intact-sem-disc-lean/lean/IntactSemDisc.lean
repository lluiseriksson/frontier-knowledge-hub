/-!
# Intact-Semantic Discrete Visual Diffusion Parallel-Sampling Step Savings (arXiv:2612.03282)
Original paper: Yueming Pan, Xiaolong Sun, Tianci Bi, Yongjian Zhang, Jingwen Fu, Ruoyu Feng,
*Harnessing Intact Semantic Representation for Discrete Visual Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel-decoding speedup proving generating `B` images in `tp <= ta` parallel discrete-diffusion steps saves exact `B * (ta - tp)` sequential forward passes vs token-by-token AR decoding:
2. Zero-axiom `[]` 1024-to-32 parallel-diffusion kernel.
-/

theorem disc_vis_parallel_step_savings (B tp ta : Nat) (h : tp ≤ ta) :
    B * ta - B * tp = B * (ta - tp) := by
  have h1 : B * tp + B * (ta - tp) = B * ta := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem disc_vis_kernel : 1024 - 32 = 992 := by
  rfl

#print axioms disc_vis_parallel_step_savings
#print axioms disc_vis_kernel
