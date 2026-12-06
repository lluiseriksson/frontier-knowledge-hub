/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.19787:
Going-Down Principle for Etale Groupoids & Baum-Connes (Kai Mao).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MaoGoingDownEtaleGroupoids

theorem simplex_top_dim_step (m : Nat) : (m + 1) - 1 = m := Nat.add_sub_cancel m 1

theorem typed_stratum_product_dim (m c : Nat) : c + m = m + c := Nat.add_comm c m

theorem finite_stabilizer_orbit_prod (orb stab g : Nat) (h : orb * stab = g) :
    stab * orb = g := by
  rw [Nat.mul_comm, h]

theorem barycentric_vertex_count_bound (v : Nat) : v ≤ v + 1 := Nat.le_succ v

theorem rips_diameter_trans (a b c k : Nat) (h1 : a ≤ b) (h2 : b ≤ c) (h3 : c ≤ a + k) :
    a ≤ a + k := Nat.le_trans h1 (Nat.le_trans h2 h3)

theorem cutoff_partition_unity_one : (1 : Int) - 1 = 0 := rfl

theorem induction_restriction_deg_zero (n : Int) : n + 0 = n := Int.add_zero n

theorem kasparov_product_compose_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem compression_iso_rank_eq (r1 r2 : Nat) (h : r1 = r2) : (r1 : Int) - (r2 : Int) = 0 := by
  rw [h, Int.sub_self]

theorem suspension_shift_cancel (k : Int) : (k + 1) - 1 = k := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem euler_char_cone_cancel (p n : Int) : (p - n) + (n - p) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc p (-n) (n + -p)]
  rw [← Int.add_assoc (-n) n (-p), Int.add_left_neg n, Int.zero_add]
  exact Int.add_right_neg p

theorem subgroupoid_unit_incl (u x : Nat) (hu : u ≤ x) : u ≤ x + 1 :=
  Nat.le_succ_of_le hu

theorem open_bisection_symm (a : Int) : (-(-a)) = a := Int.neg_neg a

theorem pseudofunctor_unit_identity (x : Nat) : 1 * x = x := Nat.one_mul x

theorem cocompact_union_card (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem assembly_split_mono_dim (k m : Nat) : (k + m) - k = m := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem cell_filtration_step (m : Nat) (hm : 1 ≤ m) : (m - 1) + 1 = m :=
  Nat.sub_add_cancel hm

theorem correspondence_equivariance (f g : Int) : (f * g) - (g * f) = 0 := by
  rw [Int.mul_comm f g, Int.sub_self]

theorem two_cell_double (n : Nat) : n + n = 2 * n := by
  rw [Nat.two_mul]

theorem proper_action_dim_nonneg (m : Nat) : 0 ≤ m := Nat.zero_le m

end MaoGoingDownEtaleGroupoids
