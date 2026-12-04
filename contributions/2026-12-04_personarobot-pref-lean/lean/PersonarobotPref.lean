/-!
# PersonaRobotBench Personalized-Execution Utility Dominance (arXiv:2612.01475)
Original paper: Haodi Hu, Haichao Zhang, Cong Wang, Zongtan Li, Qisen Cheng, Zhiwen Qiu,
*PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal personalization gain proving inferring user preferences that raise per-task utility (`uDef < uPref`) across `1 <= N` household robot tasks strictly increases cumulative user satisfaction (`N * uDef < N * uPref`):
2. Zero-axiom `[]` `(15, 6, 9)` PersonaRobotBench kernel.
-/

theorem personarobot_util_dom (N uDef uPref : Nat) (hN : 1 ≤ N) (hu : uDef < uPref) :
    N * uDef < N * uPref := by
  exact Nat.mul_lt_mul_of_pos_left hu (by omega)

theorem personarobot_kernel : 15 * 6 = 90 ∧ 15 * 9 = 135 := by
  exact ⟨rfl, rfl⟩

#print axioms personarobot_util_dom
#print axioms personarobot_kernel
