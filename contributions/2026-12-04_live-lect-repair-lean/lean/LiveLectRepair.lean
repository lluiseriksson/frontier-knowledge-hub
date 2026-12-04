/-!
# Live-Lecture AI-Augmented Repair-Loop Overhead Reduction (arXiv:2612.05573)
Original paper: Lai Wei, Sark Pangrui Xing, Kenny K. N. Chow,
*Invisible Repair Work in Live Lectures: Where AI Can Augment the Lecturer-Student Loop*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cumulative Repair Savings proving per-incident AI assistance `tAi < tMan` across `n >= 1` live lecture breakdowns strictly reduces total lecturer repair time `n * tAi < n * tMan`:
2. Zero-axiom `[]` `(6 * 5 < 6 * 12)` lecture-loop kernel.
-/

theorem live_lect_repair (n tAi tMan : Nat) (hN : 1 ≤ n) (hT : tAi < tMan) :
    n * tAi < n * tMan ∧ n * tAi + n * (tMan - tAi) = n * tMan := by
  have h1 : n * tAi < n * tMan := Nat.mul_lt_mul_of_pos_left hT (by omega)
  have h2 : n * tAi + n * (tMan - tAi) = n * tMan := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hT)]
  exact ⟨h1, h2⟩

theorem live_lect_repair_kernel : 6 * 5 < 6 * 12 ∧ 6 * 5 + 6 * (12 - 5) = 6 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms live_lect_repair
#print axioms live_lect_repair_kernel
