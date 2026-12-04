/-!
# ReSOAR Responsive Agentic Robot Emergency-Stop Distance Savings (arXiv:2612.02952)
Original paper: Jan Stiefel, Arthur Alleaume, Jonathan Allen, Qi Wu, Brendan Tidd, Jiajun Liu,
*ReSOAR: Towards Responsive and Self-organizing Agentic Robot Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reaction-distance bound proving cutting stop-command latency from `t_slow` to `t_fast <= t_slow` at speed `v` shortens coasting distance by exact `v * (t_slow - t_fast)`:
2. Zero-axiom `[]` emergency-stop braking kernel.
-/

theorem resoar_stop_distance_savings (v tf ts : Nat) (h : tf ≤ ts) :
    v * tf ≤ v * ts ∧ v * ts - v * tf = v * (ts - tf) := by
  have h1 : v * tf + v * (ts - tf) = v * ts := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  exact ⟨by omega, by omega⟩

theorem resoar_kernel : 15 * 40 - 15 * 4 = 15 * (40 - 4) := by
  rfl

#print axioms resoar_stop_distance_savings
#print axioms resoar_kernel
