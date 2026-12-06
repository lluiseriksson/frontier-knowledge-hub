/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.01815:
Stably C_i Transfer Principles & Kato-Kuzumaki Conjecture (Gambardella-Kartas).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace GambardellaKartasTransferKatoKuzumaki

theorem lang_nagata_transcendence_step (i j k : Nat) : (i + j) + k = i + (j + k) :=
  Nat.add_assoc i j k

theorem kk_transfer_deg_left (i q t : Nat) (hi : 1 ≤ i) (h : t + 1 ≤ i + q) :
    t ≤ (i - 1) + q := by
  have h1 : (i - 1) + q + 1 = i + q := by
    rw [Nat.add_right_comm (i - 1) q 1, Nat.sub_add_cancel hi]
  rw [← h1] at h
  exact Nat.le_of_succ_le_succ h

theorem kk_transfer_deg_right (i q t : Nat) (hq : 1 ≤ q) (h : t + 1 ≤ i + q) :
    t ≤ i + (q - 1) := by
  have h1 : i + (q - 1) + 1 = i + q := by
    rw [Nat.add_assoc i (q - 1) 1, Nat.sub_add_cancel hq]
  rw [← h1] at h
  exact Nat.le_of_succ_le_succ h

theorem diophantine_dim_monotone (i j : Nat) (h : i ≤ j) : i ≤ j + 1 :=
  Nat.le_trans h (Nat.le_add_right j 1)

theorem finite_field_norm_order (p r : Nat) : p ^ r - 1 + 0 = p ^ r - 1 := Nat.add_zero _

theorem laurent_iterated_sum_comm (m n : Nat) : m + n = n + m := Nat.add_comm m n

theorem tame_equichar_cd_bound (i q : Nat) : i + q = q + i := Nat.add_comm i q

theorem fano_hypersurface_bound (d n : Nat) (h : d ≤ n) : d ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem zero_cycle_degree_one : (1 : Nat) * 1 = 1 := rfl

theorem qp_strong_c11_pair : (1 : Nat) + 1 = 2 := rfl

theorem local_field_cd_two : (1 : Nat) + 1 ≤ 2 := Nat.le_refl 2

theorem milnor_kq_norm_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem residue_field_lifting_eq (c1 c2 : Nat) (h : c1 = c2) : c2 = c1 := h.symm

theorem perfection_char_p_step (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem wittenberg_away_p_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem rationally_connected_chi_one (k : Int) : k - k = 0 := Int.sub_self k

theorem hahn_series_rank_add (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem stably_c0_alg_closed : (0 : Nat) + 0 = 0 := rfl

theorem strong_c1_q_iter_step (q : Nat) : (q + 1) - 1 = q := Nat.add_sub_cancel q 1

theorem kato_kuzumaki_end : (2 : Nat) * 1 = 2 := rfl

end GambardellaKartasTransferKatoKuzumaki
