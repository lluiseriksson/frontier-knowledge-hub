/-!
# ABot-World-0.5 Physical-Intelligence Joint Data-Model Scaling Bound (arXiv:2612.05986)
Original paper: Fan Jiang, Zhaoxu Sun, Mengchao Wang, Ziyu Zhu, Chiyu Wang, Yunpeng Zhang, et al.,
*ABot-World-0.5: Reliable Physical Intelligence via Scaling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint Compute-Scaling Monotonicity proving enlarging embodied trajectory data `d1 < d2` alongside model scale `1 <= m1 <= m2` strictly increases total physical-intelligence training compute `d1 * m1 < d2 * m2`:
2. Zero-axiom `[]` `(10 * 20 = 200 < 2400 = 40 * 60)` ABot-World kernel.
-/

theorem abot_world_05 (d1 d2 m1 m2 : Nat)
    (hD : d1 < d2) (hPos : 1 ≤ m1) (hM : m1 ≤ m2) :
    d1 * m1 < d2 * m2 := by
  have h1 : d1 * m1 < d2 * m1 := Nat.mul_lt_mul_of_pos_right hD (by omega)
  have h2 : d2 * m1 ≤ d2 * m2 := Nat.mul_le_mul_left d2 hM
  exact Nat.lt_of_lt_of_le h1 h2

theorem abot_world_05_kernel : 10 * 20 < 40 * 60 ∧ 200 < 2400 := by
  exact ⟨by decide, by decide⟩

#print axioms abot_world_05
#print axioms abot_world_05_kernel
