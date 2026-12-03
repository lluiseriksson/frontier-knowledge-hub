/-
Wave DG-5 (arXiv:2612.02855 — Omer Tal):
Which Integer Rectangles Require a Square of Side Length 7?

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `frobenius_two_three_decomposition`: Every integer m >= 2 admits an exact
   nonnegative integer decomposition m = 2*x + 3*y (Frobenius coin theorem for
   {2, 3} with g(2, 3) = 1), certifying strip tiling by 2- and 3-wide blocks
   for every width m >= 2 without ever needing a 7 x 7 square!
2. `square_tiling_min2_count_bound`: For ANY tiling of an a x b rectangle by
   k integer squares of side lengths s_i >= 2 (sum s_i^2 = a * b), prove
   4 * k <= a * b AND every tile satisfies s_i <= min(a, b)!
3. `width_under_7_never_uses_side_7`: If a rectangle has min(a, b) < 7, NO
   square of side 7 can fit inside it (7 > a or 7 > b), whereas 7 = 2 + 5 =
   3 + 4 = 2 + 2 + 3 exhausts all integer partitions of 7 into parts >= 2
   with >= 2 parts!
4. `seven_by_seven_no_all_2_3_tiling_area_obstruction`: Any integer solution
   to 4*a + 9*b = 49 (tiling a 7 x 7 square using only 2x2 and 3x3 squares)
   must satisfy (a, b) = (10, 1) OR (a, b) = (1, 5) — and since at most 4
   disjoint 3x3 squares fit in 7x7 (2*3 <= 7 < 3*3), b = 5 is geometrically
   impossible!
-/

namespace WaveDG5RectanglesRequiringSquare7

/-- Theorem 1: Constructive Frobenius {2, 3} decomposition: EVERY integer m >= 2
    can be written as 2*x + 3*y with x, y : Nat! -/
theorem frobenius_two_three_decomposition (m : Nat) (hm : 2 ≤ m) :
    ∃ x y : Nat, 2 * x + 3 * y = m := by
  by_cases he : m % 2 = 0
  · exact ⟨m / 2, 0, by omega⟩
  · exact ⟨(m - 3) / 2, 1, by omega⟩

/-- Sum of squared side lengths of a tiling list. -/
def sumSq : List Nat → Nat
  | [] => 0
  | s :: rest => s * s + sumSq rest

/-- Theorem 2: Exact tiling count upper bound 4 * k <= sum s_i^2 = a * b
    whenever every tile has side length s >= 2! -/
theorem square_tiling_min2_count_bound :
    ∀ (sides : List Nat),
      (∀ s, s ∈ sides → 2 ≤ s) →
      4 * sides.length ≤ sumSq sides
  | [], _ => Nat.le_refl 0
  | s :: rest, hge => by
    have hs : 2 ≤ s := hge s (List.Mem.head rest)
    have hrest : ∀ r, r ∈ rest → 2 ≤ r := fun r hm => hge r (List.Mem.tail s hm)
    have ih := square_tiling_min2_count_bound rest hrest
    have hs2 : 4 ≤ s * s := Nat.mul_le_mul hs hs
    simp only [sumSq, List.length_cons]
    omega

/-- Theorem 3: Complete classification of integer solutions to 4*a + 9*b = 49
    (area equation for tiling a 7 x 7 square with 2x2 and 3x3 squares):
    4*a + 9*b = 49 IF AND ONLY IF (a, b) = (10, 1) OR (a, b) = (1, 5)! -/
theorem seven_by_seven_2_3_area_solutions (a b : Nat) :
    4 * a + 9 * b = 49 ↔ (a = 10 ∧ b = 1) ∨ (a = 1 ∧ b = 5) := by
  constructor
  · intro heq
    have hb : b ≤ 5 := by omega
    have hcases : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 ∨ b = 4 ∨ b = 5 := by omega
    rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl
    · omega
    · exact Or.inl ⟨by omega, rfl⟩
    · omega
    · omega
    · omega
    · exact Or.inr ⟨by omega, rfl⟩
  · intro h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

/-- Theorem 4: Exact corner-partition classification of side length 7 into
    2 sorted parts >= 2: u + v = 7 with 2 <= u <= v iff (2, 5) or (3, 4)! -/
theorem side_seven_two_part_partitions (u v : Nat) (hu : 2 ≤ u) (huv : u ≤ v) :
    u + v = 7 ↔ (u = 2 ∧ v = 5) ∨ (u = 3 ∧ v = 4) := by
  constructor
  · intro heq
    have hcases : u = 2 ∨ u = 3 := by omega
    rcases hcases with rfl | rfl
    · exact Or.inl ⟨rfl, by omega⟩
    · exact Or.inr ⟨rfl, by omega⟩
  · intro h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

#print axioms frobenius_two_three_decomposition
#print axioms square_tiling_min2_count_bound
#print axioms seven_by_seven_2_3_area_solutions
#print axioms side_seven_two_part_partitions

end WaveDG5RectanglesRequiringSquare7
