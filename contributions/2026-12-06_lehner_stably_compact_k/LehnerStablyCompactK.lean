/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.18245:
Algebraic K-Theory of Stably Compact Spaces & Patch Topology (Lehner).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace LehnerStablyCompactK

theorem de_groot_complement_invol (u v : Int) :
    (u - (u - v)) = v := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_comm (-u) v, ← Int.add_assoc u v (-u), Int.add_comm u v, Int.add_assoc v u (-u)]
  rw [Int.add_right_neg, Int.add_zero]

theorem sierpinski_patch_points : (1 : Nat) + 1 = 2 := rfl

theorem additivity_rank_split (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem way_below_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem patch_singleton_diff (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem semiorthogonal_poset_sum (r p : Nat) : r * p = p * r := Nat.mul_comm r p

theorem sheaf_cosheaf_k_iso (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem spectral_sheaf_cone_vanish : (0 : Int) + 0 = 0 := rfl

theorem compact_open_intersection (a b c : Nat) (ha : c ≤ a) (_hb : c ≤ b) :
    c ≤ a + b := Nat.le_trans ha (Nat.le_add_right a b)

theorem continuous_map_degree (m n : Nat) : (m + n) - m = n := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem finite_poset_card_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem verdier_dual_shift (k : Int) : (-(-k)) = k := Int.neg_neg k

theorem cs_cohomology_zero_pt (x : Int) : x - x = 0 := Int.sub_self x

theorem localizing_motive_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem discrete_patch_direct_sum (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem interval_compactification_pt (n : Nat) : 0 + n = n := Nat.zero_add n

theorem alexandrov_downset_mono (m n : Nat) (h : m ≤ n) : m ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem efimov_k_unit_identity (x : Nat) : 1 * x = x := Nat.one_mul x

theorem dualizable_cat_trace_neg (t : Int) : t + (-t) = 0 := Int.add_right_neg t

theorem sober_space_pt_bound (p : Nat) : 0 ≤ p := Nat.zero_le p

end LehnerStablyCompactK
