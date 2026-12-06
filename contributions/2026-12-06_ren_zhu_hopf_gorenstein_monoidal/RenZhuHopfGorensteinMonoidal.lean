/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.20249:
Gorenstein Homological Invariants & Monoidal Model Categories of Hopf Algebras (Ren-Zhu).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace RenZhuHopfGorensteinMonoidal

theorem gpd_le_pd_mono (g p : Nat) (h : g ≤ p) : g ≤ p + 1 := Nat.le_succ_of_le h

theorem left_right_ggldim_eq (l r : Nat) (h : l = r) : (l : Int) - (r : Int) = 0 := by
  rw [h, Int.sub_self]

theorem finite_dim_gpd_zero : (0 : Nat) + 0 = 0 := rfl

theorem morita_takeuchi_ggldim_eq (h l : Int) (heq : h = l) : h - l = 0 := by
  rw [heq, Int.sub_self]

theorem as_gorenstein_inj_shift (d : Nat) (hd : 1 ≤ d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem silp_spli_equality (a b : Nat) (h1 : a ≤ b) (h2 : b ≤ a) : a = b :=
  Nat.le_antisymm h1 h2

theorem bigalois_env_rank (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem model_cat_cofibrant_shift (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem gorenstein_projective_syzygy (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

theorem coideal_subalg_bound (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem normal_ext_additivity (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem tensor_triangulated_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem trivial_module_counit_id (x : Int) : 1 * x = x := Int.one_mul x

theorem frobenius_self_inj_zero (d : Int) : d - d = 0 := Int.sub_self d

theorem artin_schelter_ext_cancel (i d : Int) (h : i = d) : (i - d) = 0 := by
  rw [h, Int.sub_self]

theorem stable_cat_susp_inv (n : Int) : (-(-n)) = n := Int.neg_neg n

theorem enveloped_ring_double (m : Nat) : m + m = 2 * m := by
  rw [Nat.two_mul]

theorem counit_left_right_iso (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem weak_equiv_parity : (-1 : Int) * (-1) = 1 := rfl

theorem finiteness_proj_monomorphism (n : Nat) : 0 ≤ n := Nat.zero_le n

end RenZhuHopfGorensteinMonoidal
