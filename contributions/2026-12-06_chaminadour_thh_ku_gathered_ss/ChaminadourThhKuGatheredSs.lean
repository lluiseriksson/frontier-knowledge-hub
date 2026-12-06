namespace ChaminadourThhKuGatheredSs

theorem adams_summand_v1_deg (p : Nat) : (p - 1) * 2 = 2 * p - 2 := by
  rw [Nat.mul_comm, Nat.mul_sub_left_distrib, Nat.mul_one]

theorem adams_p3_v1_degree : (3 - 1) * 2 = 4 := rfl

theorem adams_p5_v1_degree : (5 - 1) * 2 = 8 := rfl

theorem ku_bott_generator_deg : 1 * 2 = 2 := rfl

theorem divided_power_deg_sum (i j : Nat) : i + j = j + i :=
  Nat.add_comm i j

theorem divided_power_assoc (i j k : Nat) : (i + j) + k = i + (j + k) :=
  Nat.add_assoc i j k

theorem gathered_filtration_stride (r s p : Nat) : (r + s) * p = r * p + s * p :=
  Nat.add_mul r s p

theorem truncated_poly_height_step (p : Nat) (hp : 2 <= p) : p - 1 >= 1 :=
  Nat.le_sub_of_add_le hp

theorem bockstein_page_monotone (r1 r2 : Nat) (h : r1 <= r2) : r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem exact_couple_shift_cancel (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem thh_tensor_unit_rank : (1 : Nat) * 1 = 1 := rfl

theorem ku_mod_v1_cell_count (p : Nat) (hp : 1 <= p) : (p - 1) + 1 = p :=
  Nat.sub_add_cancel hp

theorem spectral_sequence_bidegree (s t : Nat) : s + t >= s :=
  Nat.le_add_right s t

theorem exterior_algebra_height_two : 1 + 1 = 2 := rfl

theorem v1_power_relation_deg (k p : Nat) : k * (p * 2) = (k * p) * 2 :=
  (Nat.mul_assoc k p 2).symm

theorem smash_product_unit_shift (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem cofiber_triangle_step (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

theorem local_p_torsion_pos (p : Nat) (hp : 1 <= p) : 1 <= p * p :=
  Nat.mul_pos hp hp

theorem filtration_skip_add (n : Nat) : 1 + n = n + 1 :=
  Nat.add_comm 1 n

theorem bar_spectral_deg_mul (m n : Nat) : m * n = n * m :=
  Nat.mul_comm m n

end ChaminadourThhKuGatheredSs
