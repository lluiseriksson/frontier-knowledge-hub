/-!
# AutoRankCS Reference-Free Clustering F1 Monotonicity (arXiv:2612.04124)
Original paper: Monica Leone, Alberto Gasparin, Sebastian Steindl, Laura Aina, Nikos Voskarides,
*AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal harmonic F1 monotonicity theorem proving `p1 <= p2` and `r1 <= r2` implies `F1(p1, r1) <= F1(p2, r2)` in exact cleared-denominator form `p1*r1*(p2+r2) <= p2*r2*(p1+r1)`:
2. Zero-axiom `[]` clustering-ranking kernel.
-/

theorem autorankcs_f1_monotone (p1 r1 p2 r2 : Nat) (hp : p1 ≤ p2) (hr : r1 ≤ r2) :
    p1 * r1 * (p2 + r2) ≤ p2 * r2 * (p1 + r1) := by
  have hL : p1 * r1 * (p2 + r2) = p1 * p2 * r1 + p1 * r1 * r2 := by
    rw [Nat.mul_add]
    have t1 : p1 * r1 * p2 = p1 * p2 * r1 := by rw [Nat.mul_right_comm]
    omega
  have hR : p2 * r2 * (p1 + r1) = p1 * p2 * r2 + p2 * r1 * r2 := by
    rw [Nat.mul_add]
    have t1 : p2 * r2 * p1 = p1 * p2 * r2 := by rw [Nat.mul_right_comm, Nat.mul_comm p2 p1]
    have t2 : p2 * r2 * r1 = p2 * r1 * r2 := by rw [Nat.mul_right_comm]
    omega
  have a1 : p1 * p2 * r1 ≤ p1 * p2 * r2 := Nat.mul_le_mul_left (p1 * p2) hr
  have a2 : p1 * (r1 * r2) ≤ p2 * (r1 * r2) := Nat.mul_le_mul_right (r1 * r2) hp
  have a2' : p1 * r1 * r2 ≤ p2 * r1 * r2 := by
    rw [Nat.mul_assoc, Nat.mul_assoc]; exact a2
  omega

theorem autorankcs_kernel : 7 * 6 * (8 + 7) ≤ 8 * 7 * (7 + 6) := by
  decide

#print axioms autorankcs_f1_monotone
#print axioms autorankcs_kernel
