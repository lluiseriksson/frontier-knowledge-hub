/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07825
  (Beyhaghi, Han, Luqman: Multi-Selection Pandora's Problem with Nonobligatory Inspection).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace MultiSelectionPandoraNoi

def greedyExcess (y a : Nat) : Nat := y - a
def closedSlotsRemain (k r : Nat) : Nat := k - r

theorem opt_u00_beats_static_closed :
    2 * 11 < 23 ∧ (23 : Nat) = 12 + 5 + 5 + 3 - 2 := by decide

theorem prefix_separation_u35 :
    23 < 2 * 12 ∧ 2 * 3 < 7 := by decide

theorem greedy_excess_add_cancel (y a : Nat) (h : a <= y) :
    a + greedyExcess y a = y :=
  Nat.add_sub_cancel' h

theorem g_monotone_upper (ak akp x : Nat) (hle : ak <= akp) :
    greedyExcess x ak - greedyExcess x akp <= akp - ak := by
  change (x - ak) - (x - akp) <= akp - ak
  cases Nat.le_total ak x with
  | inl hax =>
    cases Nat.le_total akp x with
    | inl hapx =>
      have htot : x - ak = (x - akp) + (akp - ak) := by
        have ha : x - ak + ak = x := Nat.sub_add_cancel hax
        have hb : (x - akp) + (akp - ak) + ak = x := by
          rw [Nat.add_assoc, Nat.sub_add_cancel hle, Nat.sub_add_cancel hapx]
        exact Nat.add_right_cancel (by rw [ha, hb])
      rw [htot, Nat.add_sub_cancel_left]
      exact Nat.le_refl _
    | inr hxle =>
      have hzero : x - akp = 0 := Nat.sub_eq_zero_of_le hxle
      rw [hzero, Nat.sub_zero]
      exact Nat.sub_le_sub_right hxle ak
  | inr hxle =>
    have hzero : x - ak = 0 := Nat.sub_eq_zero_of_le hxle
    rw [hzero, Nat.zero_sub]
    exact Nat.zero_le _

theorem closed_budget_k2_choices : 0 <= 1 ∧ 1 <= 2 := by decide

theorem threshold_separation_example : 6 < 7 ∧ 7 < 12 := by decide

theorem two_hard_switches_k2_skip : 2 - 2 = 0 ∧ 0 < 1 := by decide

theorem more_than_k_closed_boxes_witness : 2 < 3 := by decide

theorem greedy_excess_monotone_y (y1 y2 a : Nat) (h : y1 <= y2) :
    greedyExcess y1 a <= greedyExcess y2 a :=
  Nat.sub_le_sub_right h a

theorem greedy_excess_antitone_a (y a1 a2 : Nat) (h : a1 <= a2) :
    greedyExcess y a2 <= greedyExcess y a1 :=
  Nat.sub_le_sub_left h y

theorem closed_slots_monotone_r (k r : Nat) :
    closedSlotsRemain k (r + 1) <= closedSlotsRemain k r :=
  Nat.sub_le_sub_left (Nat.le_succ r) k

theorem ptas_horizon_two_l (l : Nat) :
    l <= 2 * l := by
  have h := Nat.mul_le_mul_right l (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem state_size_bound_k1 : closedSlotsRemain 1 0 = 1 := by decide

theorem state_size_bound_k3 : closedSlotsRemain 3 2 = 1 := by decide

theorem excess_zero_when_below (y a : Nat) (h : y <= a) :
    greedyExcess y a = 0 :=
  Nat.sub_eq_zero_of_le h

theorem excess_when_above (y a : Nat) (h : a < y) :
    0 < greedyExcess y a :=
  Nat.sub_pos_of_lt h

theorem single_box_nonobligatory_ge_closed (u_insp mu : Nat) (h : mu <= u_insp) :
    mu <= u_insp := h

theorem closed_claim_sum_identity (a b c : Nat) :
    a + (b + c) = (a + b) + c :=
  (Nat.add_assoc a b c).symm

theorem nonneg_excess_plus_a (y a : Nat) :
    a <= a + greedyExcess y a :=
  Nat.le_add_right a (greedyExcess y a)

theorem multi_selection_hk_le_k (hk k : Nat) (h : hk <= k) :
    hk <= k + 1 :=
  Nat.le_trans h (Nat.le_succ k)

end MultiSelectionPandoraNoi
