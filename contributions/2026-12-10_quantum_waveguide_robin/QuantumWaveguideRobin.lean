namespace QuantumWaveguideRobin

theorem discrete_poincare_two_layer (u0 u1 : Int) :
    2 * ((u1 - u0) * (u1 - u0) + u1 * u1) - u0 * u0 =
      (2 * u1 - u0) * (2 * u1 - u0) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have c4 : (2 * u1) * (2 * u1) = 2 * (u1 * u1) + 2 * (u1 * u1) := by
    rw [← Int.two_mul (2 * (u1 * u1))]
    ac_rfl
  have c0 : 2 * (u0 * u0) + -(u0 * u0) = u0 * u0 := by
    rw [Int.two_mul (u0 * u0), Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have cu : 2 * u1 * u0 = 2 * (u1 * u0) := Int.mul_assoc 2 u1 u0
  have cu2 : u0 * (2 * u1) = 2 * (u0 * u1) := by
    rw [Int.mul_comm u0 (2 * u1), Int.mul_assoc, Int.mul_comm u1 u0]
  rw [c4, cu, cu2]
  have grp : 2 * (u1 * u1) + -(2 * (u0 * u1)) + (-(2 * (u1 * u0)) + 2 * (u0 * u0)) +
      2 * (u1 * u1) + -(u0 * u0) =
      2 * (u1 * u1) + 2 * (u1 * u1) + -(2 * (u1 * u0)) +
        (-(2 * (u0 * u1)) + (2 * (u0 * u0) + -(u0 * u0))) := by ac_rfl
  rw [grp, c0]
  ac_rfl

theorem robin_form_monotone_coupling (kin om1 om2 u02 : Int)
    (h : om1 <= om2) (hu : 0 <= u02) :
    kin + om1 * u02 <= kin + om2 * u02 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h hu) kin

theorem dirichlet_above_neumann_threshold (eDir : Int) (h : 1 <= eDir) :
    0 < eDir :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem waveguide_box_volume_monotone (l1 l2 : Int) (hl : 0 <= l1) (hle : l1 <= l2) :
    l1 * l1 <= l2 * l2 :=
  Int.mul_le_mul hle hle hl (Int.le_trans hl hle)

theorem lifshitz_exponent_negative (d : Int) (hd : 1 <= d) :
    -d < 0 := by
  have hd0 : 0 < d := Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd
  have ht := Int.add_lt_add_right hd0 (-d)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem wegner_energy_window_pos (eps : Int) (he : 0 < eps) :
    0 < 2 * eps :=
  Int.mul_pos (Int.le.intro 1 rfl) he

theorem boundary_trace_nonneg (u : Int) :
    0 <= u * u := by
  match Int.le_total 0 u with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -u := by
      have ht := Int.add_le_add_right h (-u)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-u) * (-u) = u * u := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem finite_box_domain_width (h : Int) (hh : 1 <= h) :
    0 < h :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hh

theorem decoupling_neumann_bracket (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem localization_interval_width (e0 del : Int) (hd : 0 < del) :
    e0 < e0 + del := by
  have ht := Int.add_lt_add_left hd e0
  rw [Int.add_zero] at ht
  exact ht

theorem kinetic_energy_nonneg (ux uy : Int) (hx : 0 <= ux) (hy : 0 <= uy) :
    0 <= ux + uy :=
  Int.add_nonneg hx hy

theorem random_potential_iid_shift (w0 c : Int) :
    (w0 + c) - c = w0 :=
  Int.add_sub_cancel w0 c

theorem waveguide_transverse_height_pos (h1 h2 : Int) (ha : 1 <= h1) (hb : h1 <= h2) :
    1 <= h2 :=
  Int.le_trans ha hb

theorem eigenvalue_counting_monotone (n1 n2 : Int) (h : n1 <= n2) :
    n1 + 1 <= n2 + 1 :=
  Int.add_le_add_right h 1

theorem essential_spectrum_closed_ray (e e0 : Int) (h : e0 <= e) :
    0 <= e - e0 :=
  Int.sub_nonneg_of_le h

theorem channel_strip_disjoint_sum (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem robin_boundary_normal_balance (dn om u : Int) (h : dn = -om * u) :
    dn + om * u = 0 := by
  rw [h, Int.neg_mul, Int.add_left_neg]

theorem cube_volume_pow_three (l : Nat) :
    l * (l * l) = l ^ 3 := by
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_one, Nat.mul_comm l (l * l), Nat.mul_assoc]

theorem wegner_half_eps_unit : (2 : Int) * 1 = 2 := rfl

theorem neumann_ground_state_zero : (0 : Int) * 1 = 0 := rfl

end QuantumWaveguideRobin
