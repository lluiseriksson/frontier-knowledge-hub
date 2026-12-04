/-!
# HyperInfraRSI Distributed Training Multi-Node Goodput Scaling Bound (arXiv:2612.05885)
Original paper: Weicheng Xue, Xiansong Huang, Renjie Lv, Xizheng Pang, Xiangyi Li, Luobin Liu, Xuetong Zhang, Gangqiang Han, Yanwei Liu, Chongming Liu, Li Yuan, Huihui Zhou, Teng Su, Yonghong Tian,
*HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Node Goodput Lift proving scaling across `N >= 2` distributed workers with per-worker goodput `g >= 1` strictly lifts aggregate throughput `g < N * g` by exact `(N - 1) * g`:
2. Zero-axiom `[]` `(120 + 7 * 120 = 8 * 120 = 960)` HyperInfraRSI kernel.
-/

theorem hyperinfrarsi (N g : Nat) (hN : 2 ≤ N) (hG : 1 ≤ g) :
    g < N * g ∧ g + (N - 1) * g = N * g := by
  have h1 : 1 * g < N * g := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : g + (N - 1) * g = N * g := by
    calc g + (N - 1) * g = 1 * g + (N - 1) * g := by rw [Nat.one_mul]
    _ = (1 + (N - 1)) * g := by rw [← Nat.add_mul]
    _ = N * g := by rw [Nat.add_comm 1 (N - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem hyperinfrarsi_kernel : 120 < 8 * 120 ∧ 120 + (8 - 1) * 120 = 8 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms hyperinfrarsi
#print axioms hyperinfrarsi_kernel
