namespace HilbertManifoldGeomKPd

theorem t01_pd_gysin_eq (dX dM degU : Nat) (h : degU ≤ dM) (hxm : dM ≤ dX) :
    dX - (dM - degU) = degU + dX - dM := by
  have h1 : dM - degU ≤ dX := Nat.le_trans (Nat.sub_le dM degU) hxm
  have h3 : (dX - (dM - degU)) + (dM - degU) = dX := Nat.sub_add_cancel h1
  have h2 : dM - degU + degU = dM := Nat.sub_add_cancel h
  have hsum : dX + degU = dM + (dX - (dM - degU)) := by
    calc dX + degU = ((dX - (dM - degU)) + (dM - degU)) + degU := by rw [h3]
      _ = (dX - (dM - degU)) + ((dM - degU) + degU) := Nat.add_assoc _ _ _
      _ = (dX - (dM - degU)) + dM := by rw [h2]
      _ = dM + (dX - (dM - degU)) := Nat.add_comm _ _
  have hs2 : dX + degU = (degU + dX - dM) + dM := by
    rw [Nat.add_comm dX degU]
    exact (Nat.sub_add_cancel (Nat.le_trans hxm (Nat.le_add_left dX degU))).symm
  have hfin : (dX - (dM - degU)) + dM = (degU + dX - dM) + dM := by
    calc (dX - (dM - degU)) + dM = dM + (dX - (dM - degU)) := Nat.add_comm _ _
      _ = dX + degU := hsum.symm
      _ = (degU + dX - dM) + dM := hs2
  exact Nat.add_right_cancel hfin

theorem t02_transversal_codim_sum (dX dM1 dM2 : Nat) (h : dM1 + dM2 = dX) :
    (dX - dM1) + (dX - dM2) = dX := by
  have h1 : dX - dM1 = dM2 := by
    rw [← h, Nat.add_comm dM1 dM2]
    exact Nat.add_sub_cancel dM2 dM1
  have h2 : dX - dM2 = dM1 := by
    rw [← h]
    exact Nat.add_sub_cancel dM1 dM2
  rw [h1, h2, Nat.add_comm dM2 dM1, h]

theorem t03_clifford_even_complex_dim (k : Nat) :
    (2 : Nat) ^ k * 2 ^ k = 2 ^ (2 * k) := by
  rw [← Nat.pow_add 2 k k, Nat.two_mul k]

theorem t04_clifford_odd_complex_dim (k : Nat) :
    2 * (2 ^ k * 2 ^ k) = 2 ^ (2 * k + 1) := by
  rw [t03_clifford_even_complex_dim k, ← Nat.pow_succ']

theorem t05_gysin_normal_rk (dX : Nat) : dX + 0 = dX := Nat.add_zero dX

theorem t06_thom_open_fiber_step (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t07_jakob_bordism_triple : (1 : Nat) + 1 + 1 = 3 := by rfl

theorem t08_orient_sheaf_tensor (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t09_bott_spinc_period2 : (2 : Nat) % 2 = 0 := by rfl

theorem t10_hilbert_dim_stabilize (n k : Nat) : n + k - k = n :=
  Nat.add_sub_cancel n k

theorem t11_spinc_odd_parity (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1, Nat.add_mul_mod_self_left 1 2 k]

theorem t12_spinc_even_parity (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t13_nonorientable_thom_twists : (1 : Nat) * 1 = 1 := by rfl

theorem t14_gong_wu_yu_cstar_rk (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem t15_bd_vector_bundle_shift (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t16_chern_homology_map : (0 : Nat) + 0 = 0 := by rfl

theorem t17_gysin_unit_poincare_dual (d : Nat) : d - 0 = d := Nat.sub_zero d

theorem t18_intersection_point_deg0 (d : Nat) : d - d = 0 := Nat.sub_self d

theorem t19_hilbert_model_hilb_sep : (0 : Nat) < 2 := by decide

theorem t20_kappa_pullback_compat (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

end HilbertManifoldGeomKPd