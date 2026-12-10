namespace CoreShellAttractor

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem flux_transmission_jump_zero (b1 d1 b2 d2 : Int)
    (h : b1 * d1 = b2 * d2) :
    b1 * d1 - b2 * d2 = 0 := by
  rw [h, Int.sub_self]

theorem energy_form_coercive (b1 b2 bmin g1 g2 : Int)
    (hb1 : bmin <= b1) (hb2 : bmin <= b2) :
    bmin * (g1 * g1 + g2 * g2) <= b1 * (g1 * g1) + b2 * (g2 * g2) := by
  rw [Int.mul_add]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right hb1 (sq_nonneg g1))
    (Int.mul_le_mul_of_nonneg_right hb2 (sq_nonneg g2))

theorem reaction_lipschitz_gap (q v1 v2 : Int)
    (hq : 0 <= q) (hv : v1 <= v2) :
    q * v1 <= q * v2 :=
  Int.mul_le_mul_of_nonneg_left hv hq

theorem oxygen_concentration_bound (v cstar : Int) (h : v <= cstar) :
    0 <= cstar - v :=
  Int.sub_nonneg_of_le h

theorem domain_energy_nonneg (b g : Int) (hb : 0 <= b) :
    0 <= b * (g * g) :=
  Int.mul_nonneg hb (sq_nonneg g)

theorem interface_continuity_zero (u1 u2 : Int) (h : u1 = u2) :
    u1 - u2 = 0 := by
  rw [h, Int.sub_self]

theorem piecewise_h2_norm_split (n1 n2 : Int) :
    0 <= n1 * n1 + n2 * n2 :=
  Int.add_nonneg (sq_nonneg n1) (sq_nonneg n2)

theorem reaction_force_bounded (f m : Int) (h : f <= m) :
    0 <= m - f :=
  Int.sub_nonneg_of_le h

theorem semigroup_mild_time_split (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

theorem attractor_absorption_radius (u r : Int) (h : u <= r) :
    0 <= r - u :=
  Int.sub_nonneg_of_le h

theorem shell_layer_count_pos (i : Nat) : 0 < i + 1 := Nat.zero_lt_succ i

theorem diffusivity_strict_pos (b1 b2 : Int) (h1 : 0 < b1) (h2 : 0 < b2) :
    0 < b1 + b2 :=
  Int.add_pos h1 h2

theorem poincare_coercive_constant (c v : Int) (hc : 0 < c) (hv : 0 < v) :
    0 < c * v :=
  Int.mul_pos hc hv

theorem zero_boundary_dirichlet : (0 : Int) * 0 = 0 := rfl

theorem harmonic_laplacian_zero (l : Int) (h : l = 0) :
    -l = 0 := by
  rw [h, Int.neg_zero]

theorem shell_core_partition_sum (s1 s2 : Int) (h : s1 + s2 = 0) :
    s1 = -s2 := by
  have hsub : (s1 + s2) - s2 = 0 - s2 := congrArg (fun z => z - s2) h
  rw [Int.add_sub_cancel, Int.zero_sub] at hsub
  exact hsub

theorem lipschitz_constant_nonneg (l : Int) (hl : 0 <= l) :
    0 <= 2 * l :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hl

theorem attractor_compactness_order (d1 d2 : Nat) (h : d1 <= d2) :
    d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem dissipation_margin_nonneg (e d : Int) (h : d <= e) :
    0 <= e - d :=
  Int.sub_nonneg_of_le h

theorem steady_state_time_assoc (t1 t2 t3 : Nat) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Nat.add_assoc t1 t2 t3

end CoreShellAttractor
