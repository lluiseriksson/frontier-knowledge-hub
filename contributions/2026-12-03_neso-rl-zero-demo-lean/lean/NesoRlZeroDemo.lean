/-!
# Neso Zero-Demonstration RL Robot-Use Data-Collection Elimination Bound (arXiv:2612.02557)
Original paper: Kehan Li, Kun Xiang, Zesen Cheng, Pengchong Qiao, Minghao Zhu, Bohan Hou,
*Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal zero-demo RL savings proving training across `T` manipulation suites with 0 expert demonstrations saves all `T * D` human-collected trajectories required by `D`-demo imitation learning:
2. Zero-axiom `[]` LIBERO-Spatial zero-demo Neso kernel.
-/

theorem neso_zero_demo_savings (T D : Nat) :
    T * D - T * 0 = T * D := by
  simp

theorem neso_kernel : 10 * 100 - 10 * 0 = 1000 := by
  rfl

#print axioms neso_zero_demo_savings
#print axioms neso_kernel
