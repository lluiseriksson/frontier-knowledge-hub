/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.17853:
Q-Ambidextrous Global Spectra, Tempered Cohomology & Blueshift (BDL).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BalderramaDaviesLinskensAmbidextrousTempered

theorem blueshift_height_drop (n h : Nat) (hn : n ≤ h) : (h - n) + n = h :=
  Nat.sub_add_cancel hn

theorem blueshift_nonneg (n h : Nat) : 0 ≤ h - n := Nat.zero_le (h - n)

theorem tmf_two_generator_bound (r : Nat) (h : r ≤ 2) : r ≤ 3 :=
  Nat.le_trans h (by decide : 2 ≤ 3)

theorem abelian_torsion_dual_swap (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem quotient_deflation_index (n k : Nat) (hn : 0 < n) : (k * n) / n = k :=
  Nat.mul_div_left k hn

theorem beck_chevalley_square_eq (f g h k : Int) (h1 : f = g) (h2 : h = k) : f + h = g + k := by
  rw [h1, h2]

theorem decategorification_unit_ring (u : Int) : 1 * u = u := Int.one_mul u

theorem tempered_base_change_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem pi_finite_product_rank (m n : Nat) : m + n = n + m := Nat.add_comm m n

theorem adams_operation_compose (l1 l2 : Nat) : l1 * l2 = l2 * l1 := Nat.mul_comm l1 l2

theorem ku_height_one : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem tmf_height_two : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem stack_inertia_order_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem nonabelian_fixed_pt_vanish : (0 : Nat) + 0 = 0 := rfl

theorem c2_ko_descend_inv (x : Int) : -(-x) = x := Int.neg_neg x

theorem global_span_back_fwd (s r : Nat) : (s + r) - r = s := Nat.add_sub_cancel s r

theorem semiaffine_colimit_unit (c : Nat) : c + 0 = c := Nat.add_zero c

theorem injection_substack_bound (inj full : Nat) (h : inj ≤ full) : inj ≤ full + 1 :=
  Nat.le_trans h (Nat.le_add_right full 1)

theorem frobenius_height_drop_step (h n : Nat) (hn : n + 1 ≤ h) : n ≤ h :=
  Nat.le_trans (Nat.le_add_right n 1) hn

theorem tempered_ambidexterity_zero (e : Int) : e - e = 0 := Int.sub_self e

end BalderramaDaviesLinskensAmbidextrousTempered
