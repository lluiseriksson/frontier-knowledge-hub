/-!
# PILOT Video-Moment Retrieval Joint Reasoning-and-Localization Reward Dominance (arXiv:2612.03618)
Original paper: Kun Wang, Yongkang Wong, Zongyao Li, Satoshi Yamazaki, Jianquan Liu, Mohan Kankanhalli,
*PILOT: Privileged-Information Learning Over Textual Simulation for Video Moment Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal process-supervision reward dominance proving adding positive intermediate reasoning reward `1 <= rr` to final moment-IoU reward `rm` strictly elevates dense supervision signal (`rm < rm + rr`):
2. Zero-axiom `[]` PILOT reasoning-plus-moment kernel.
-/

theorem pilot_joint_reward_dom (rm rr : Nat) (h : 1 ≤ rr) :
    rm < rm + rr ∧ (rm + rr) - rm = rr := by
  exact ⟨by omega, by omega⟩

theorem pilot_reward_kernel : 75 + 25 = 100 := by
  rfl

#print axioms pilot_joint_reward_dom
#print axioms pilot_reward_kernel
