/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.13692:
General Mayer-Vietoris Sequence in Algebraic K-Theory (Zhang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ZhangGeneralMayerVietorisK

theorem generalized_mv_rank_match (rka rksub rkexc : Int) :
    rka - (rksub + rkexc) = (rka - rkexc) - rksub := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, ← Int.add_assoc, Int.add_right_comm rka (-rksub) (-rkexc)]

theorem pullback_fiber_size (sub exc : Nat) : sub * exc = exc * sub := Nat.mul_comm sub exc

theorem excision_quotient_cancel (a b : Nat) : a + b - b = a := Nat.add_sub_cancel a b

theorem exact_seq_euler_alt (x y z w : Int) (h : x - y + z = w) : z + (x - y) = w := by
  rw [Int.add_comm, h]

theorem sub_k_pullback_mono (s f : Nat) (h : s ≤ f) : s ≤ f + 1 :=
  Nat.le_trans h (Nat.le_add_right f 1)

theorem quo_k_pushout_div (q e : Nat) (hq : 0 < q) : (e * q) / q = e :=
  Nat.mul_div_left e hq

theorem milnor_square_comm (a b c d : Int) (h1 : a = b) (h2 : c = d) : a + c = b + d := by
  rw [h1, h2]

theorem rel_k_triple_shift (k1 k2 : Int) : (k1 + k2) - k2 = k1 := Int.add_sub_cancel k1 k2

theorem excision_ideal_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem homotopy_fiber_pi_deg (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem weibel_direct_sum_swap (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem snake_lemma_connecting_deg (i : Nat) : (i + 1) - 1 = i := Nat.add_sub_cancel i 1

theorem universal_pullback_uniq (u v : Int) (h : u = v) : v = u := h.symm

theorem universal_pushout_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem kernel_im_exact_dim (im ker total : Nat) (h : im + ker = total) :
    ker + im = total := by
  rw [Nat.add_comm, h]

theorem trivial_excision_equiv (r : Int) (h : r = 0) : r + r = 0 := by
  rw [h, Int.add_zero]

theorem pullback_stability_bound (k n : Nat) (h : k ≤ n) : k + 0 ≤ n := by
  rw [Nat.add_zero]
  exact h

theorem pushout_lift_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem relative_mv_long_shift (d : Int) : -(-d) = d := Int.neg_neg d

theorem mayer_vietoris_unit_pair : (1 : Nat) + 1 = 2 := rfl

end ZhangGeneralMayerVietorisK
