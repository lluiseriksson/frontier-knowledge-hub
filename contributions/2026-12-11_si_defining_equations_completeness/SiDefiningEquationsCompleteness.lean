namespace SiDefiningEquationsCompleteness

theorem si_2018_system_incomplete (neq nunits : Nat) (h1 : neq = 7) (h2 : nunits = 8) :
    neq < nunits := by
  subst h1; subst h2; decide

theorem radian_completion_exact (neq nrad nunits : Nat)
    (h1 : neq = 7) (h2 : nrad = 1) (h3 : nunits = 8) :
    neq + nrad = nunits := by
  subst h1; subst h2; subst h3; decide

theorem steradian_is_radian_squared_exp (e_rad e_sr : Nat) (hr : e_rad = 1) (hsr : e_sr = 2) :
    e_sr = 2 * e_rad := by
  subst hr; subst hsr; decide

theorem cesium_hyperfine_value (nu : Nat) (h : nu = 9192631770) :
    9000000000 < nu := by
  subst h; decide

theorem speed_of_light_value (c : Nat) (h : c = 299792458) :
    299000000 < c ∧ c < 300000000 := by
  subst h; constructor <;> decide

theorem luminous_efficacy_k_cd (kcd : Nat) (h : kcd = 683) :
    680 < kcd ∧ kcd < 690 := by
  subst h; constructor <;> decide

theorem second_definition_identity (num nu : Nat) (h : num = nu) (hpos : 0 < nu) :
    num / nu = 1 := by
  subst h; exact Nat.div_self hpos

theorem rank_nullity_one_degree_freedom (nvars neqs : Nat) (h1 : nvars = 8) (h2 : neqs = 7) :
    nvars - neqs = 1 := by
  subst h1; subst h2; decide

theorem completed_system_zero_nullity (nvars neqs : Nat) (h1 : nvars = 8) (h2 : neqs = 8) :
    nvars - neqs = 0 := by
  subst h1; subst h2; decide

theorem dimensional_vector_length (d_base d_ang : Nat) (h1 : d_base = 7) (h2 : d_ang = 1) :
    d_base + d_ang = 8 := by
  subst h1; subst h2; decide

theorem k_cd_watt_exponents :
    3 - 2 - 1 = 0 := by
  decide

theorem phi_full_angle_positive (n_turns : Nat) (hn : 1 <= n_turns) :
    2 <= 2 * n_turns :=
  Nat.mul_le_mul_left 2 hn

theorem base_unit_count_monotone (a b : Nat) (h : a <= b) :
    a + 1 <= b + 1 :=
  Nat.add_le_add_right h 1

theorem defining_constant_exact_zero_unc (u : Nat) (hu : u = 0) :
    u + u = 0 := by
  subst hu; decide

theorem avogadro_scale_pos (m : Nat) (hm : 0 < m) :
    0 < 602214076 * m :=
  Nat.mul_pos (by decide) hm

theorem planck_h_exponent_order (e1 e2 : Nat) (h1 : e1 = 34) (h2 : e2 = 42) :
    e1 < e2 := by
  subst h1; subst h2; decide

theorem kelvin_k_cd_disjoint_exp (e_k e_cd : Int) (hk : e_k = 0) (hcd : e_cd = 1) :
    e_k + e_cd = 1 := by
  subst hk; subst hcd; decide

theorem dimensional_exponent_add (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem dimensional_scaling_assoc (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem lumen_candela_steradian_balance (e_lm e_cd e_sr : Nat)
    (h1 : e_cd = 1) (h2 : e_sr = 2) (h3 : e_lm = e_cd + e_sr) :
    e_lm = 3 := by
  subst h1; subst h2; subst h3; decide

end SiDefiningEquationsCompleteness
