/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11702
  Luo et al. — WorldRender: A Multi-Modal and Multi-Fidelity Dataset for
  Proxy-Conditioned World Modeling (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace WorldrenderProxyWorldModeling

def visBandScaled (d100 : Int) : Int := 15 + 3 * d100

def gapInterval (tH tR delta : Int) : Int := (tR - delta) - (tH + delta)

theorem visBandScaled_pos {d : Int} (hd : 0 <= d) :
    0 < visBandScaled d := by
  unfold visBandScaled
  have h3 : 0 <= 3 * d := Int.mul_nonneg (by decide) hd
  exact Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_right h3)

theorem visBandScaled_monotone {d1 d2 : Int} (h : d1 <= d2) :
    visBandScaled d1 <= visBandScaled d2 := by
  unfold visBandScaled
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (by decide)) 15

theorem visBandScaled_zero : visBandScaled 0 = 15 := rfl

theorem vis_upper_margin {err d : Int} (h : err <= visBandScaled d) :
    0 <= visBandScaled d - err :=
  Int.sub_nonneg_of_le h

theorem gapInterval_nonneg {tH tR delta : Int} (h : tH + 2 * delta <= tR) :
    0 <= gapInterval tH tR delta := by
  unfold gapInterval
  have h1 : 0 <= tR - (tH + 2 * delta) := Int.sub_nonneg_of_le h
  rw [Int.two_mul delta, ← Int.add_assoc tH delta delta] at h1
  rw [Int.sub_eq_add_neg (a := tR) (b := tH + delta + delta)] at h1
  rw [Int.neg_add (a := tH + delta) (b := delta)] at h1
  rw [Int.sub_eq_add_neg (a := tR) (b := delta), Int.sub_eq_add_neg (a := tR + -delta) (b := tH + delta)]
  rw [Int.add_comm tR (-delta), Int.add_assoc (-delta) tR (-(tH + delta))]
  rw [Int.add_comm (-delta) (tR + -(tH + delta))]
  rw [← Int.add_assoc tR (-(tH + delta)) (-delta)] at h1
  exact h1

theorem interval_nonempty_gap {tStart tEnd : Int} (h : tStart <= tEnd) :
    0 <= tEnd - tStart :=
  Int.sub_nonneg_of_le h

theorem revisit_overlap_card_le {s inter : Nat} (h : s <= inter) :
    0 <= inter - s := by
  have _hs : s <= inter := h
  exact Nat.zero_le _

theorem unit_cos_upper_margin {dot normProd : Int} (h : dot <= normProd) :
    0 <= normProd - dot :=
  Int.sub_nonneg_of_le h

theorem unit_cos_lower_margin {dot normProd : Int} (h : -normProd <= dot) :
    0 <= dot + normProd := by
  have h1 : 0 <= dot - (-normProd) := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg, Int.neg_neg] at h1
  exact h1

theorem dot_product_comm (a1 b1 a2 b2 : Int) :
    a1 * b1 + a2 * b2 = b1 * a1 + b2 * a2 := by
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem dot_product_neg_left (a1 b1 a2 b2 : Int) :
    (-a1) * b1 + (-a2) * b2 = -(a1 * b1 + a2 * b2) := by
  rw [Int.neg_mul a1 b1, Int.neg_mul a2 b2, ← Int.neg_add (a := a1 * b1) (b := a2 * b2)]

theorem proxy_voxel_count_pos (v : Nat) : 0 < v + 1 := Nat.succ_pos v

theorem modality_count_min (m : Nat) (hm : 2 <= m) : 1 <= m :=
  Nat.le_trans (by decide) hm

theorem fidelity_level_count_pos (f : Nat) (hf : 1 <= f) : 0 < f := hf

theorem trajectory_step_monotone (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem camera_extrinsic_dim : (3 : Nat) + 1 = 4 := rfl

theorem depth_abs_symm (z d : Int) : (z - d) + (d - z) = 0 := by
  rw [Int.sub_eq_add_neg (a := z) (b := d), Int.sub_eq_add_neg (a := d) (b := z)]
  rw [Int.add_comm d (-z), ← Int.add_assoc (z + -d) (-z) d]
  rw [Int.add_assoc z (-d) (-z), Int.add_comm (-d) (-z), ← Int.add_assoc z (-z) (-d)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg d

theorem occlusion_mask_compl_sum (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_comm 1 (-p)]
  rw [← Int.add_assoc p (-p) 1, Int.add_right_neg, Int.zero_add]

theorem dino_pair_count_pos (c : Nat) (hc : 1 <= c) : 0 < c := hc

theorem metric_norm_sq_add_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

end WorldrenderProxyWorldModeling
