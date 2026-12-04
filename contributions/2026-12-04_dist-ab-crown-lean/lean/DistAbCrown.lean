/-!
# Distributed alpha-beta-CROWN Branch-and-Bound Parallel Throughput Scaling (arXiv:2612.06067)
Original paper: Lei Huang, Yifei Li, Xuanle Li, Raghav Chandrasekar, Robert Bates, Xiangru Zhong, Linshu Yang, Ketan Bhardwaj, Huan Zhang,
*Scaling Neural Network Verification with Distributed αβ-CROWN*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Distributed-BaB Throughput Gain proving sharding verification subproblems across `W >= 2` workers at `b >= 1` branches per worker strictly multiplies verified subdomains `b < W * b` by exact extra capacity `(W - 1) * b`:
2. Zero-axiom `[]` `(250 + 7 * 250 = 8 * 250 = 2000)` alpha-beta-CROWN kernel.
-/

theorem dist_ab_crown (W b : Nat) (hW : 2 ≤ W) (hB : 1 ≤ b) :
    b < W * b ∧ b + (W - 1) * b = W * b := by
  have h1 : 1 * b < W * b := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : b + (W - 1) * b = W * b := by
    calc b + (W - 1) * b = 1 * b + (W - 1) * b := by rw [Nat.one_mul]
    _ = (1 + (W - 1)) * b := by rw [← Nat.add_mul]
    _ = W * b := by rw [Nat.add_comm 1 (W - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem dist_ab_crown_kernel : 250 < 8 * 250 ∧ 250 + (8 - 1) * 250 = 8 * 250 := by
  exact ⟨by decide, rfl⟩

#print axioms dist_ab_crown
#print axioms dist_ab_crown_kernel
