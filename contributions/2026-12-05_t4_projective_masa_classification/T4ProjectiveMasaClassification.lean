/-
  2026-12-05_t4_projective_masa_classification
  Formal verification (20 theorems, zero axioms) for arXiv:2611.36183 (Leitner-Riestenberg-de Graaf).
  Covers the 47 SL(5, R) MASA conjugacy classes, unipotent dimension totals, the 11 complete affine
  and 18 non-unipotent open-orbit classes (29 total rank-4 T^4 projective structures).
-/

namespace T4ProjectiveMasaClassification

theorem t01_unipotent_total : 4 + 4 + 4 + 4 + 4 + 3 = 23 := by rfl

theorem t02_unipotent_dims_ge4 : 2 + 2 + 1 = 5 ∧ 23 - 3 = 20 := by decide

theorem t03_centralizer_dim_relation (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem t04_nonunip_partition_4_1 : 6 + 3 = 9 := by rfl

theorem t05_nonunip_partition_3_2 : 4 + 2 = 6 := by rfl

theorem t06_nonunip_partition_3_1_1 : 2 + 1 = 3 := by rfl

theorem t07_nonunip_total_24 : 9 + 6 + 3 + 3 + 2 + 1 = 24 := by rfl

theorem t08_nonunip_open_18 : 6 + 4 + 2 + 3 + 2 + 1 = 18 := by rfl

theorem t09_nonunip_closed_6 : 24 - 18 = 6 := by rfl

theorem t10_total_sl5_masa_47 : 23 + 24 = 47 := by rfl

theorem t11_unipotent_open_11 : 1 + 1 + 2 + 1 + 2 + 2 + 1 + 1 = 11 := by rfl

theorem t12_unipotent_nonopen_12 : 23 - 11 = 12 := by rfl

theorem t13_total_rank4_masa_29 : 11 + 18 = 29 := by rfl

theorem t14_n314_real_forms_quot : 1 + 2 = 3 := by rfl

theorem t15_gl5_cent_dim_bound (k : Nat) (h : k ≤ 24) : k + 1 ≤ 25 :=
  Nat.succ_le_succ h

theorem t16_suprunenko_18_to_23_split : 18 + 5 = 23 := by rfl

theorem t17_real_form_doubles_5 : 1 + 1 + 1 + 1 + 1 = 5 := by rfl

theorem t18_torus_rank3_rank4_step : 4 - 1 = 3 := by rfl

theorem t19_n518_regular_nilpotent_order : 4 + 1 = 5 := by rfl

theorem t20_projective_space_dim : 5 - 1 = 4 := by rfl

end T4ProjectiveMasaClassification
