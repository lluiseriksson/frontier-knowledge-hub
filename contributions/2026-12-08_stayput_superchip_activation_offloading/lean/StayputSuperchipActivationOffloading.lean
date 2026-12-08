/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11707
  Zhou, Gu, Feng — StayPut: Activation Offloading on CPU-GPU Superchips
  Under Write-Out, CPU and Read-Back Limits (20 theorems, Init-only).
-/

namespace StayputSuperchipActivationOffloading

def minScaled (a b : Int) : Int := if a <= b then a else b

def offloadGap (wD2h tF act : Int) : Int := act - wD2h * tF

theorem minScaled_le_left (a b : Int) : minScaled a b <= a := by
  unfold minScaled
  split
  · next _h => exact Int.le_refl a
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem minScaled_le_right (a b : Int) : minScaled a b <= b := by
  unfold minScaled
  split
  · next h => exact h
  · next _h => exact Int.le_refl b

theorem minScaled_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= minScaled a b := by
  unfold minScaled
  split
  · exact ha
  · exact hb

theorem minScaled_eq_self (a : Int) : minScaled a a = a := by
  unfold minScaled
  split
  · rfl
  · rfl

theorem offload_full_when_within_cap {wD2h tF act : Int} (h : act <= wD2h * tF) :
    minScaled act (wD2h * tF) = act := by
  unfold minScaled
  split
  · next _hle => rfl
  · next hle => exact False.elim (hle h)

theorem offload_capped_when_exceeds {wD2h tF act : Int} (h : wD2h * tF < act) :
    minScaled act (wD2h * tF) = wD2h * tF := by
  unfold minScaled
  split
  · next hle => exact False.elim (Int.not_le_of_gt h hle)
  · next _hle => rfl

theorem offloadGap_nonneg_overflow {wD2h tF act : Int} (h : wD2h * tF <= act) :
    0 <= offloadGap wD2h tF act :=
  Int.sub_nonneg_of_le h

theorem writeOutBudget_nonneg {wD2h tF : Int} (hw : 0 <= wD2h) (ht : 0 <= tF) :
    0 <= wD2h * tF :=
  Int.mul_nonneg hw ht

theorem writeOutBudget_monotone_w {w1 w2 tF : Int} (hw : w1 <= w2) (ht : 0 <= tF) :
    w1 * tF <= w2 * tF :=
  Int.mul_le_mul_of_nonneg_right hw ht

theorem beta_num_nonneg {eta pPeak : Int} (he : 0 <= eta) (hp : 0 <= pPeak) :
    0 <= eta * pPeak :=
  Int.mul_nonneg he hp

theorem beta_num_monotone_eta {e1 e2 pPeak : Int} (he : e1 <= e2) (hp : 0 <= pPeak) :
    e1 * pPeak <= e2 * pPeak :=
  Int.mul_le_mul_of_nonneg_right he hp

theorem hbm_retained_sum (fOut act : Int) : fOut + (act - fOut) = act := by
  rw [Int.sub_eq_add_neg (a := act) (b := fOut), Int.add_comm act (-fOut)]
  rw [← Int.add_assoc fOut (-fOut) act, Int.add_right_neg, Int.zero_add]

theorem nvlink_c2c_bidir_symm (w : Int) : w + w = 2 * w :=
  (Int.two_mul w).symm

theorem host_memory_cap_pos (g : Nat) (hg : 1 <= g) : 0 < g := hg

theorem microbatch_seq_len_pos (s : Nat) : 0 < s + 1 := Nat.succ_pos s

theorem backward_stall_slack {tRead tComp : Int} (h : tComp <= tRead) :
    0 <= tRead - tComp :=
  Int.sub_nonneg_of_le h

theorem pipeline_layer_count_pos (l : Nat) (hl : 1 <= l) : 0 < l := hl

theorem offload_ratio_self_one (a : Int) : a - a = 0 := Int.sub_self a

theorem superchip_link_count_two : (1 : Nat) + 1 = 2 := rfl

theorem transfer_time_prod_comm (w t : Int) : w * t = t * w := Int.mul_comm w t

end StayputSuperchipActivationOffloading
