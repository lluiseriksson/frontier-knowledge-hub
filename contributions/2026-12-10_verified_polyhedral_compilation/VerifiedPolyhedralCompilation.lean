namespace VerifiedPolyhedralCompilation

theorem tile_quotient_lower (b q step : Nat) (h : step * q <= b) :
    0 <= b - step * q := by
  have _h := h
  exact Nat.zero_le (b - step * q)

theorem tile_remainder_lt (q r step b : Nat) (hr : r < step) (heq : step * q + r = b) :
    b < step * (q + 1) := by
  have h1 : step * q + r < step * q + step := Nat.add_lt_add_left hr (step * q)
  rw [heq] at h1
  have h2 : step * (q + 1) = step * q + step := by rw [Nat.mul_add, Nat.mul_one]
  rw [← h2] at h1
  exact h1

theorem strip_mine_reconstruction (step q r : Nat) :
    (step * q + r) - step * q = r := by
  rw [Nat.add_comm (step * q) r, Nat.add_sub_cancel]

theorem refinement_transitive (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Int.le_trans h1 h2

theorem extraction_order_preserved (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem lexicographic_prefix_eq (x y d : Int) (h : x = y) :
    x + d = y + d := by
  rw [h]

theorem loop_nest_dimension_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem parallel_loop_gap (x y : Int) (h : x < y) :
    0 < y - x :=
  Int.sub_pos_of_lt h

theorem domain_polyhedron_upper (x hi : Int) (h : x <= hi) :
    0 <= hi - x :=
  Int.sub_nonneg_of_le h

theorem schedule_index_offset (i off : Nat) :
    (i + off) - off = i :=
  Nat.add_sub_cancel i off

theorem band_permutability_nonneg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem tiling_bijection_card (n m : Nat) (h : n = m) :
    m = n :=
  h.symm

theorem loop_bound_affine_shift (b1 b2 s : Int) (h : b1 <= b2) :
    b1 + s <= b2 + s :=
  Int.add_le_add_right h s

theorem step_size_positive (s : Nat) (h : 0 < s) :
    1 <= s :=
  h

theorem blocked_index_sum (i1 i2 i3 : Nat) :
    (i1 + i2) + i3 = i1 + (i2 + i3) :=
  Nat.add_assoc i1 i2 i3

theorem memory_stride_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem instruction_count_zero : (0 : Nat) + 0 = 0 := rfl

theorem dependence_distance_zero (d : Int) :
    d - d = 0 :=
  Int.sub_self d

theorem witness_matrix_rows_pos (r : Nat) :
    0 < r + 1 :=
  Nat.succ_pos r

theorem compiler_correctness_id (s : Int) :
    s + 0 = s :=
  Int.add_zero s

end VerifiedPolyhedralCompilation
