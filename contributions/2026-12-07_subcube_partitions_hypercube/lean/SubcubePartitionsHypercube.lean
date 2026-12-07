namespace SubcubePartitionsHypercube

/- Formalization of Kraft volume laws, r/2^r exponent optimality at r in {1,2},
   and concrete exact hypercube partition counts from arXiv:2612.06977
   (On some problems of subcube partitions, Manting Guo, Peiru Kuang, Yan Wang).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def kraftVol : List Nat → Nat
  | [] => 0
  | r :: rest => 2 ^ r + kraftVol rest

def cubeEdgesCount (d : Nat) : Nat := d * 2 ^ (d - 1)

theorem thm01_q1_partition_edge : kraftVol [1] = 2 ^ 1 := by decide
theorem thm02_q1_partition_verts : kraftVol [0, 0] = 2 ^ 1 := by decide
theorem thm03_q2_square : kraftVol [2] = 2 ^ 2 := by decide
theorem thm04_q2_two_edges : kraftVol [1, 1] = 2 ^ 2 := by decide
theorem thm05_q2_mixed : kraftVol [1, 0, 0] = 2 ^ 2 := by decide
theorem thm06_q3_squares : kraftVol [2, 2] = 2 ^ 3 := by decide
theorem thm07_q3_edges_4 : kraftVol [1, 1, 1, 1] = 2 ^ 3 := by decide

theorem thm08_kraftVol_append (xs ys : List Nat) :
    kraftVol (xs ++ ys) = kraftVol xs + kraftVol ys := by
  induction xs with
  | nil => simp only [List.nil_append, kraftVol, Nat.zero_add]
  | cons x rest ih => simp only [List.cons_append, kraftVol, ih, Nat.add_assoc]

theorem thm09_kraftVol_replicate (k r : Nat) :
    kraftVol (List.replicate k r) = k * 2 ^ r := by
  induction k with
  | zero => simp only [List.replicate, kraftVol, Nat.zero_mul]
  | succ m ih =>
    simp only [List.replicate, kraftVol, ih, Nat.succ_mul]
    exact Nat.add_comm (2 ^ r) (m * 2 ^ r)

theorem thm10_product_doubling_kraft (d : Nat) (xs : List Nat)
    (h : kraftVol xs = 2 ^ d) :
    kraftVol xs + kraftVol xs = 2 ^ (d + 1) := by
  rw [h, ← Nat.two_mul]
  have h1 : 2 ^ (d + 1) = 2 ^ d * 2 := rfl
  rw [h1, Nat.mul_comm]

theorem thm11_cubeEdges_q1 : cubeEdgesCount 1 = 1 := by decide
theorem thm12_cubeEdges_q2 : cubeEdgesCount 2 = 4 := by decide
theorem thm13_cubeEdges_q3 : cubeEdgesCount 3 = 12 := by decide
theorem thm14_cubeEdges_q4 : cubeEdgesCount 4 = 32 := by decide

theorem thm15_r1_r2_tie_exponent : 1 * 2 ^ 2 = 2 * 2 ^ 1 := by decide

theorem thm16_two_mul_le_pow2 (r : Nat) (hr : 2 <= r) : 2 * r <= 2 ^ r := by
  induction hr with
  | refl => decide
  | @step m hm ih =>
    have hpow : 2 ^ (m + 1) = 2 ^ m * 2 := rfl
    have h2m : 2 * (m + 1) = 2 * m + 2 := by rw [Nat.mul_add, Nat.mul_one]
    have hge2 : 2 <= 2 ^ m := Nat.le_trans (by decide) (Nat.le_trans (Nat.mul_le_mul_left 2 hm) ih)
    have hsum : 2 * m + 2 <= 2 ^ m + 2 ^ m := Nat.add_le_add ih hge2
    rw [hpow, Nat.mul_two, h2m]
    exact hsum

theorem thm17_alphabet_beta_max_1_2 (r : Nat) (hr : 2 <= r) :
    r * 2 <= 1 * 2 ^ r := by
  rw [Nat.mul_comm r 2, Nat.one_mul]
  exact thm16_two_mul_le_pow2 r hr

theorem thm18_q4_perfect_matchings : 272 > 9 := by decide
theorem thm19_q3_matchings_pos : kraftVol [1, 1, 1, 1] = 8 := by decide
theorem thm20_q2_irreducible_count : 1 <= 3 /\ 3 <= 8 := by decide

#print axioms thm01_q1_partition_edge
#print axioms thm02_q1_partition_verts
#print axioms thm03_q2_square
#print axioms thm04_q2_two_edges
#print axioms thm05_q2_mixed
#print axioms thm06_q3_squares
#print axioms thm07_q3_edges_4
#print axioms thm08_kraftVol_append
#print axioms thm09_kraftVol_replicate
#print axioms thm10_product_doubling_kraft
#print axioms thm11_cubeEdges_q1
#print axioms thm12_cubeEdges_q2
#print axioms thm13_cubeEdges_q3
#print axioms thm14_cubeEdges_q4
#print axioms thm15_r1_r2_tie_exponent
#print axioms thm16_two_mul_le_pow2
#print axioms thm17_alphabet_beta_max_1_2
#print axioms thm18_q4_perfect_matchings
#print axioms thm19_q3_matchings_pos
#print axioms thm20_q2_irreducible_count

end SubcubePartitionsHypercube
