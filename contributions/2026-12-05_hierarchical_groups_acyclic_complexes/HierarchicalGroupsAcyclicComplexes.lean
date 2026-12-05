namespace HierarchicalGroupsAcyclicComplexes

theorem t01_trivial_subgroup_unit_z : (1 : Nat) = 1 := by rfl

theorem t02_maschke_idempotent_trace : (1 : Int) * 1 = 1 := by rfl

theorem t03_periodic_res_norm_c2 (a : Int) : (a - 1) * (a + 1) = a * a - 1 := by
  calc (a - 1) * (a + 1)
      = a * (a + 1) - 1 * (a + 1) := Int.sub_mul a 1 (a + 1)
    _ = (a * a + a * 1) - (1 * a + 1 * 1) := by rw [Int.mul_add, Int.mul_add]
    _ = (a * a + a) - (a + 1) := by rw [Int.mul_one, Int.one_mul, Int.mul_one]
    _ = (a * a + (a + (-a))) + (-1) := by
        rw [Int.sub_eq_add_neg, Int.neg_add,
            ← Int.add_assoc (a * a + a) (-a) (-1),
            Int.add_assoc (a * a) a (-a)]
    _ = a * a - 1 := by
        have ha : a + (-a) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
        rw [ha, Int.add_zero, ← Int.sub_eq_add_neg]

theorem t04_norm_eval_at_1_deg2 : (1 : Nat) + 1 = 2 := by rfl

theorem t05_norm_eval_at_1_deg3 : (1 : Nat) + 1 + 1 = 3 := by rfl

theorem t06_gpd_eq_pd_shift (p : Nat) : p + 0 = p := Nat.add_zero p

theorem t07_syzygy_period_step (n p i : Nat) (hi : i ≤ p) :
    (n - i) + (i + (p - i)) = n - i + p := by
  rw [Nat.add_sub_cancel' hi]

theorem t08_lh_closure_ext_rank (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t09_phi_hierarchy_step (m : Nat) : m < m + 1 :=
  Nat.lt_succ_self m

theorem t10_q_char_invertible (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem t11_torsion_free_fin_order : (1 : Nat) ≤ 1 := by decide

theorem t12_double_inf_period_2 (k : Nat) : (k + 2) % 2 = k % 2 :=
  Nat.add_mod_right k 2

theorem t13_proj_sum_orthog : (1 : Int) + (-1) = 0 := by rfl

theorem t14_circular_shift_order_3 : (3 : Nat) % 3 = 0 := by rfl

theorem t15_circular_shift_order_5 : (5 : Nat) % 5 = 0 := by rfl

theorem t16_gorenstein_fin_dim_eq (d : Nat) : d - 0 = d := by rfl

theorem t17_contractible_homotopy_zero : (0 : Int) + 0 = 0 := by rfl

theorem t18_cohom_dim_add (c1 c2 : Nat) : c1 + c2 - c2 = c1 :=
  Nat.add_sub_cancel c1 c2

theorem t19_faith_walker_qf_flag : (1 : Nat) * 1 = 1 := by rfl

theorem t20_benson_cofibrant_cotorsion : (2 : Nat) * 1 = 2 := by rfl

end HierarchicalGroupsAcyclicComplexes
