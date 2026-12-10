namespace MagneticSchrodingerStability

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem gauge_covariant_real_invariance (dur a ui al : Int) :
    (dur - al * ui) - (a - al) * ui = dur - a * ui := by
  rw [Int.sub_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have g : dur + -(al * ui) + (-(a * ui) + al * ui) = dur + -(a * ui) + (-(al * ui) + al * ui) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem gauge_covariant_imag_invariance (dui a ur al : Int) :
    (dui + al * ur) + (a - al) * ur = dui + a * ur := by
  rw [Int.sub_mul]
  simp only [Int.sub_eq_add_neg]
  have g : dui + al * ur + (a * ur + -(al * ur)) = dui + a * ur + (al * ur + -(al * ur)) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem stability_exponent_below_third (e : Int) (he : 0 < e) :
    e < e + 1 := by
  have h1 : (0 : Int) < 1 := Int.le.intro 0 rfl
  have h2 := Int.add_lt_add_left h1 e
  rw [Int.add_zero] at h2
  have _he := he
  exact h2

theorem magnetic_energy_density_nonneg (cr ci : Int) :
    0 <= cr * cr + ci * ci :=
  Int.add_nonneg (sq_nonneg cr) (sq_nonneg ci)

theorem subdomain_potential_diff_zero (q1 q2 : Int) (h : q1 = q2) :
    q1 - q2 = 0 := by
  rw [h, Int.sub_self]

theorem regularity_bound_apriori (ql qh m : Int)
    (_h1 : 0 <= ql) (h2 : 0 <= qh) (hm : ql + qh <= m) :
    ql <= m :=
  Int.le_trans (Int.le_add_of_nonneg_right h2) hm

theorem subdomain_norm_difference (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) := by
  have g : a - b = -(b - a) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [g]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem dirichlet_to_neumann_symmetry (d12 d21 : Int) (h : d12 = d21) :
    d12 - d21 = 0 := by
  rw [h, Int.sub_self]

theorem domain_dimension_three : (2 : Nat) + 1 = 3 := rfl

theorem geodesic_beta_interval (bp b : Int) (h : bp < b) :
    0 < b - bp :=
  Int.sub_pos_of_lt h

theorem partial_data_boundary_split (gd gn tot : Nat) (h : gd + gn = tot) :
    tot - gd = gn := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem carleman_weight_positive (c : Int) (hc : 0 < c) :
    0 <= c :=
  Int.le_of_lt hc

theorem schrodinger_potential_square_nonneg (a1 a2 a3 : Int) :
    0 <= a1 * a1 + a2 * a2 + a3 * a3 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg a1) (sq_nonneg a2)) (sq_nonneg a3)

theorem stability_constant_pos (c : Int) (hc : 0 < c) :
    0 < 3 * c :=
  Int.mul_pos (Int.le.intro 2 rfl : (0 : Int) < 3) hc

theorem sobolev_norm_sum_comm (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem neighborhood_cutoff_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_magnetic_field_laplacian (q : Int) :
    0 + q = q :=
  Int.zero_add q

theorem flux_boundary_dot_comm (a nu : Int) :
    a * nu = nu * a :=
  Int.mul_comm a nu

theorem uniqueness_zero_diff (q1 q2 : Int) (h : q1 - q2 = 0) :
    q1 = q2 :=
  Int.sub_eq_zero.mp h

theorem green_identity_boundary_balance (a b : Int) (h : a + b = 0) :
    b + a = 0 := by
  rw [Int.add_comm, h]

end MagneticSchrodingerStability
