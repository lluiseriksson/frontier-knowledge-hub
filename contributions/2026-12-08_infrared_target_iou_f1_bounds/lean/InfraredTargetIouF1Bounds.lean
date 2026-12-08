/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11300
  Zhu et al. — Infrared Small Target Detection IoU <= F1 Cross-Bound
  (20 theorems, Init-only).
-/

namespace InfraredTargetIouF1Bounds

def unionCnt (g p tp : Int) : Int := g + p - tp

def f1Den (g p : Int) : Int := g + p

theorem unionCnt_nonneg {g p tp : Int} (hp : tp <= p) (hg : 0 <= g) :
    0 <= unionCnt g p tp := by
  unfold unionCnt
  rw [Int.add_assoc g p (-tp) |> fun _ => @Int.sub_eq_add_neg (g + p) tp]
  rw [Int.add_assoc g p (-tp), <- @Int.sub_eq_add_neg p tp]
  exact Int.add_nonneg hg (Int.sub_nonneg_of_le hp)

theorem unionCnt_ge_tp {g p tp : Int} (hg : tp <= g) (hp : tp <= p) :
    tp <= unionCnt g p tp := by
  unfold unionCnt
  have h1 := Int.add_le_add hg hp
  have h2 : tp <= (g + p) - tp := by
    have hs := Int.sub_le_sub_right h1 tp
    rw [Int.add_sub_cancel] at hs
    exact hs
  exact h2

theorem unionCnt_perfect (g : Int) : unionCnt g g g = g := Int.add_sub_cancel g g

theorem unionCnt_zero_tp (g p : Int) : unionCnt g p 0 = g + p := Int.sub_zero _

theorem unionCnt_le_f1Den {g p tp : Int} (htp : 0 <= tp) :
    unionCnt g p tp <= f1Den g p :=
  Int.sub_le_self (g + p) htp

theorem iou_le_f1_cross {g p tp : Int} (htp : 0 <= tp) (hg : tp <= g) (hp : tp <= p) :
    tp * f1Den g p <= 2 * tp * unionCnt g p tp := by
  unfold f1Den unionCnt
  have hud := Int.add_le_add hg hp
  have h2u : 0 <= (g + p) - 2 * tp := by
    rw [Int.two_mul tp]
    exact Int.sub_nonneg_of_le hud
  -- tp * (g+p) <= 2*tp*(g+p - tp) <-> tp*((g+p) - 2*tp) >= 0!
  have hid : 2 * tp * (g + p - tp) - tp * (g + p) = tp * ((g + p) - 2 * tp) := by
    rw [Int.mul_sub (2 * tp) (g + p) tp, Int.mul_sub tp (g + p) (2 * tp)]
    rw [Int.mul_assoc 2 tp (g + p), Int.two_mul (tp * (g + p))]
    rw [@Int.sub_eq_add_neg (tp * (g + p) + tp * (g + p)) (2 * tp * tp)]
    rw [@Int.sub_eq_add_neg (tp * (g + p) + tp * (g + p) + -(2 * tp * tp)) (tp * (g + p))]
    rw [Int.add_assoc (tp * (g + p)) (tp * (g + p)) (-(2 * tp * tp))]
    rw [Int.add_assoc (tp * (g + p)) (tp * (g + p) + -(2 * tp * tp)) (-(tp * (g + p)))]
    rw [Int.add_comm (tp * (g + p) + -(2 * tp * tp)) (-(tp * (g + p)))]
    rw [<- Int.add_assoc (tp * (g + p)) (-(tp * (g + p))) (tp * (g + p) + -(2 * tp * tp))]
    rw [Int.add_right_neg, Int.zero_add]
    rw [Int.mul_comm (2 * tp) tp, <- @Int.sub_eq_add_neg (tp * (g + p)) (tp * (2 * tp))]
  have hnn : 0 <= 2 * tp * (g + p - tp) - tp * (g + p) := by
    rw [hid]
    exact Int.mul_nonneg htp h2u
  exact Int.le_of_sub_nonneg hnn

theorem f1_le_one_cross {g p tp : Int} (hg : tp <= g) (hp : tp <= p) :
    2 * tp <= f1Den g p := by
  unfold f1Den
  rw [Int.two_mul]
  exact Int.add_le_add hg hp

theorem iou_f1_harmonic_id (tp g p : Int) :
    tp * (2 * f1Den g p - 2 * tp) = 2 * tp * unionCnt g p tp := by
  unfold f1Den unionCnt
  rw [<- Int.mul_sub 2 (g + p) tp]
  rw [<- Int.mul_assoc tp 2 (g + p - tp), Int.mul_comm tp 2, Int.mul_assoc 2 tp (g + p - tp)]

theorem f1Den_nonneg {g p : Int} (hg : 0 <= g) (hp : 0 <= p) : 0 <= f1Den g p :=
  Int.add_nonneg hg hp

theorem f1Den_comm (g p : Int) : f1Den g p = f1Den p g := Int.add_comm g p

theorem unionCnt_comm (g p tp : Int) : unionCnt g p tp = unionCnt p g tp := by
  unfold unionCnt
  rw [Int.add_comm g p]

theorem f1Den_mono_g {g1 g2 p : Int} (h : g1 <= g2) : f1Den g1 p <= f1Den g2 p :=
  Int.add_le_add_right h p

theorem unionCnt_mono_g {g1 g2 p tp : Int} (h : g1 <= g2) : unionCnt g1 p tp <= unionCnt g2 p tp :=
  Int.sub_le_sub_right (Int.add_le_add_right h p) tp

theorem unionCnt_anti_tp {g p t1 t2 : Int} (h : t1 <= t2) : unionCnt g p t2 <= unionCnt g p t1 :=
  Int.sub_le_sub_left h (g + p)

theorem pd_le_gt {det gt : Int} (h : det <= gt) : 0 <= gt - det := Int.sub_nonneg_of_le h

theorem fa_le_pix {fa pix : Int} (h : fa <= pix) : 0 <= pix - fa := Int.sub_nonneg_of_le h

theorem unionCnt_sample : unionCnt 15 16 12 = 19 := rfl

theorem f1Den_sample : f1Den 15 16 = 31 := rfl

theorem harmonic_sample : 12 * (2 * f1Den 15 16 - 2 * 12) = 2 * 12 * unionCnt 15 16 12 := rfl

theorem f1_bound_sample : 2 * (12 : Int) <= f1Den 15 16 := by decide

end InfraredTargetIouF1Bounds
