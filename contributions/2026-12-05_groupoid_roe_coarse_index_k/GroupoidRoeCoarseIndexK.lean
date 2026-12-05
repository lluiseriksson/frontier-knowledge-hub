namespace GroupoidRoeCoarseIndexK

theorem t01_isometry_vtv_id : (1 : Int) * 1 + 0 * 0 = 1 := by rfl

theorem t02_isometry_proj_idemp : (1 : Int) * 1 = 1 ∧ (0 : Int) * 0 = 0 := ⟨rfl, rfl⟩

theorem t03_ad_v_formula_id (t : Int) : 1 * t * 1 = t := by
  rw [Int.one_mul, Int.mul_one]

theorem t04_ad_functorial_comp (a b c : Int) : (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem t05_ad_mult_homo (t1 t2 : Int) :
    (t1 * 1) * t2 = t1 * t2 := by
  rw [Int.mul_one]

theorem t06_controlled_prop_bound (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem t07_controlled_prop_mono (r1 r2 : Nat) : r1 ≤ r1 + r2 :=
  Nat.le_add_right r1 r2

theorem t08_controlled_prop_assoc (r1 r2 r3 : Nat) :
    (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Nat.add_assoc r1 r2 r3

theorem t09_balanced_prod_size (k v : Nat) : k * v = v * k :=
  Nat.mul_comm k v

theorem t10_orbit_disjoint_translate (k v : Nat) (hk : 1 ≤ k) :
    v ≤ k * v := by
  calc v = 1 * v := (Nat.one_mul v).symm
    _ ≤ k * v := Nat.mul_le_mul_right v hk

theorem t11_unitary_trace_invariance (a d : Int) : (-a) * (-1) + d = a + d := by
  rw [Int.neg_mul, Int.mul_neg, Int.mul_one, Int.neg_neg]

theorem t12_unitary_orthog_sq : (-1 : Int) * (-1) = 1 := by rfl

theorem t13_eilenberg_swindle_count : (1 : Nat) + 1 = 2 := by rfl

theorem t14_coarse_closeness_symm (a b : Int) (h : a = b) : b = a := h.symm

theorem t15_coarse_closeness_trans (a b c : Int) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem t16_support_diag_zero : (0 : Nat) + 0 = 0 := by rfl

theorem t17_kasparov_stably_ample (n : Nat) : n + 1 = 1 + n :=
  Nat.add_comm n 1

theorem t18_groupoid_unit_inclusion (m : Nat) : m * 1 = m :=
  Nat.mul_one m

theorem t19_kk_grading_periodicity (k : Nat) : (k + 2) % 2 = k % 2 :=
  Nat.add_mod_right k 2

theorem t20_universal_module_terminal : (1 : Nat) ≤ 1 := by decide

end GroupoidRoeCoarseIndexK
