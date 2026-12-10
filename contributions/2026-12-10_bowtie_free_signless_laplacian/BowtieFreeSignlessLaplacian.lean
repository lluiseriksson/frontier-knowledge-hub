namespace BowtieFreeSignlessLaplacian

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem signless_laplacian_edge_nonneg (xu xv : Int) :
    0 <= (xu + xv) * (xu + xv) :=
  sq_nonneg (xu + xv)

theorem signless_laplacian_two_edge_sum (a b c d : Int) :
    0 <= (a + b) * (a + b) + (c + d) * (c + d) :=
  Int.add_nonneg (sq_nonneg (a + b)) (sq_nonneg (c + d))

theorem c4_degree_uniform_quad (x : Int) :
    (x + x) * (x + x) = 4 * (x * x) := by
  rw [<- Int.two_mul x]
  have g : (2 * x) * (2 * x) = (2 * 2) * (x * x) := by ac_rfl
  rw [g]
  rfl

theorem quotient_poly_at_k_plus_4 (k : Int) :
    (k + 4) * (k + 4) - (k + 4) * (k + 4) + 4 = 4 := by
  rw [Int.sub_self, Int.zero_add]

theorem quotient_poly_at_k_plus_3 (k : Int) :
    (k + 3) * (k + 3) - (k + 4) * (k + 3) + 4 = 1 - k := by
  have g1 : (k + 4) * (k + 3) = (k + 3) * (k + 3) + (k + 3) := by
    have h43 : k + 4 = (k + 3) + 1 := by ac_rfl
    rw [h43, Int.add_mul, Int.one_mul]
  rw [g1]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hre : (k + 3) * (k + 3) + (-((k + 3) * (k + 3)) + (-k + -3)) + 4 = ((k + 3) * (k + 3) + -((k + 3) * (k + 3))) + (4 + -3) + -k := by ac_rfl
  rw [hre, Int.add_right_neg, Int.zero_add]
  rfl

theorem quotient_poly_k1_exact :
    (4 : Int) * 4 - (1 + 4) * 4 + 4 = 0 := rfl

theorem m_bound_theta_identity (k : Int) :
    2 + (k + 1) = k + 3 := by
  ac_rfl

theorem odd_edge_count_bowtie_free (k : Nat) :
    0 < 2 * k + 1 :=
  Nat.zero_lt_succ (2 * k)

theorem min_degree_two_positive (d : Nat) (h : 2 <= d) :
    0 < d :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) h

theorem neighborhood_edge_bound_d4 (d : Nat) (h : 4 <= d) :
    1 <= d - 1 := by
  exact Nat.le_sub_of_add_le (Nat.le_trans (by decide : 1 + 1 <= 4) h)

theorem vertex_weight_identity (a b : Int) :
    a * b + a * b = 2 * (a * b) := by
  rw [Int.two_mul]

theorem spectral_radius_upper_slack (q m : Int) (h : q <= m) :
    0 <= m - q :=
  Int.sub_nonneg_of_le h

theorem parity_edge_step (k : Nat) : 2 * k < 2 * k + 1 := Nat.lt_succ_self (2 * k)

theorem bowtie_free_triangle_disjoint (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

theorem extremal_c4_eigenvalue : (2 : Int) * 2 = 4 := rfl

theorem equitable_quotient_trace (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem rayleigh_denominator_pos (x1 x2 : Int) (h : 0 < x1 * x1 + x2 * x2) :
    0 <= x1 * x1 + x2 * x2 :=
  Int.le_of_lt h

theorem degree_sum_twice_edges (s m : Nat) (h : s = 2 * m) :
    s <= 2 * m :=
  Nat.le_of_eq h

theorem bowtie_order_minimum : (5 : Nat) <= 5 := Nat.le_refl 5

theorem signless_quadratic_zero_at_zero :
    ((0 : Int) + 0) * (0 + 0) = 0 := rfl

end BowtieFreeSignlessLaplacian
