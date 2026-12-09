/-
  arXiv:2612.10694 — ProstCam: Concept Supervision & Kernel Normalization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ProstcamConceptSimplex

def totalLoss (lCon lP lC : Int) : Int := lCon + lP + lC
def gradCam2 (a1 x1 a2 x2 : Int) : Int := a1 * x1 + a2 * x2

theorem total_loss_nonneg {lCon lP lC : Int} (h1 : 0 <= lCon) (h2 : 0 <= lP) (h3 : 0 <= lC) :
    0 <= totalLoss lCon lP lC := by
  unfold totalLoss
  exact Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem total_loss_ge_con {lCon lP lC : Int} (h2 : 0 <= lP) (h3 : 0 <= lC) :
    lCon <= totalLoss lCon lP lC := by
  unfold totalLoss
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg h2 h3)

theorem total_loss_ge_p {lCon lP lC : Int} (h1 : 0 <= lCon) (h3 : 0 <= lC) :
    lP <= totalLoss lCon lP lC := by
  unfold totalLoss
  exact Int.le_trans (Int.le_add_of_nonneg_left h1) (Int.le_add_of_nonneg_right h3)

theorem total_loss_ge_c {lCon lP lC : Int} (h1 : 0 <= lCon) (h2 : 0 <= lP) :
    lC <= totalLoss lCon lP lC := by
  unfold totalLoss
  exact Int.le_add_of_nonneg_left (Int.add_nonneg h1 h2)

theorem total_loss_monotone {c1 c2 p1 p2 k1 k2 : Int}
    (hc : c1 <= c2) (hp : p1 <= p2) (hk : k1 <= k2) :
    totalLoss c1 p1 k1 <= totalLoss c2 p2 k2 := by
  unfold totalLoss
  exact Int.add_le_add (Int.add_le_add hc hp) hk

theorem kernel_pair_sum_comp (w1 w2 : Int) :
    (w1 + w2) - w1 = w2 := by
  rw [Int.add_comm w1 w2, Int.add_sub_cancel]

theorem kernel_pair_le_den_left {w1 w2 : Int} (hw2 : 0 <= w2) : w1 <= w1 + w2 :=
  Int.le_add_of_nonneg_right hw2

theorem kernel_pair_le_den_right {w1 w2 : Int} (hw1 : 0 <= w1) : w2 <= w1 + w2 :=
  Int.le_add_of_nonneg_left hw1

theorem kernel_pair_symm (w1 w2 : Int) : w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem concept_unit_box_le {c cap : Int} (hc : c <= cap) (hcap : cap <= 1) : c <= 1 :=
  Int.le_trans hc hcap

theorem gradcam_nonneg {a1 x1 a2 x2 : Int}
    (ha1 : 0 <= a1) (hx1 : 0 <= x1) (ha2 : 0 <= a2) (hx2 : 0 <= x2) :
    0 <= gradCam2 a1 x1 a2 x2 := by
  unfold gradCam2
  exact Int.add_nonneg (Int.mul_nonneg ha1 hx1) (Int.mul_nonneg ha2 hx2)

theorem gradcam_upper_envelope {a1 x1 a2 x2 amax : Int}
    (hx1 : 0 <= x1) (hx2 : 0 <= x2) (h1 : a1 <= amax) (h2 : a2 <= amax) :
    gradCam2 a1 x1 a2 x2 <= amax * (x1 + x2) := by
  unfold gradCam2
  rw [Int.mul_add]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hx1) (Int.mul_le_mul_of_nonneg_right h2 hx2)

theorem gradcam_lower_envelope {a1 x1 a2 x2 amin : Int}
    (hx1 : 0 <= x1) (hx2 : 0 <= x2) (h1 : amin <= a1) (h2 : amin <= a2) :
    amin * (x1 + x2) <= gradCam2 a1 x1 a2 x2 := by
  unfold gradCam2
  rw [Int.mul_add]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hx1) (Int.mul_le_mul_of_nonneg_right h2 hx2)

theorem gradcam_scale_act (a1 x1 a2 x2 c : Int) :
    gradCam2 a1 (c * x1) a2 (c * x2) = c * gradCam2 a1 x1 a2 x2 := by
  unfold gradCam2
  have hm (a x : Int) : a * (c * x) = c * (a * x) := by
    rw [← Int.mul_assoc a c x, Int.mul_comm a c, Int.mul_assoc c a x]
  rw [hm a1 x1, hm a2 x2, ← Int.mul_add]

theorem gradcam_linearity_alpha (a1 a2 b1 b2 x : Int) :
    gradCam2 (a1 + b1) x (a2 + b2) x = gradCam2 a1 x a2 x + gradCam2 b1 x b2 x := by
  unfold gradCam2
  rw [Int.add_mul, Int.add_mul]
  rw [Int.add_assoc (a1 * x) (b1 * x) (a2 * x + b2 * x), Int.add_comm (b1 * x) (a2 * x + b2 * x)]
  rw [Int.add_assoc (a2 * x) (b2 * x) (b1 * x), Int.add_comm (b2 * x) (b1 * x)]
  rw [← Int.add_assoc (a1 * x) (a2 * x) (b1 * x + b2 * x)]

theorem feature_avg_den_pos {h w : Int} (hh : 0 < h) (hw : 0 < w) : 0 < h * w :=
  Int.mul_pos hh hw

theorem bin_ordinal_separation {mu1 mu2 v : Int} (h1 : mu1 <= v) (h2 : v <= mu2) :
    0 <= (v - mu1) + (mu2 - v) :=
  Int.add_nonneg (Int.sub_nonneg.mpr h1) (Int.sub_nonneg.mpr h2)

theorem bin_ordinal_gap_exact (mu1 mu2 v : Int) :
    (v - mu1) + (mu2 - v) = mu2 - mu1 := by
  have h1 : v - mu1 = v + -mu1 := Int.sub_eq_add_neg
  have h2 : mu2 - v = mu2 + -v := Int.sub_eq_add_neg
  have h3 : mu2 - mu1 = mu2 + -mu1 := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.add_comm mu2 (-v), Int.add_assoc v (-mu1) (-v + mu2)]
  rw [Int.add_comm (-mu1) (-v + mu2), Int.add_assoc (-v) mu2 (-mu1)]
  rw [← Int.add_assoc v (-v) (mu2 + -mu1), Int.add_right_neg, Int.zero_add]

theorem weak_supervision_step_drop {lOld lNew d : Int} (h : lNew + d = lOld) (hd : 0 <= d) :
    lNew <= lOld := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hd

theorem prostcam_calibration_chain {p1 p2 p3 : Int} (h1 : p1 <= p2) (h2 : p2 <= p3) :
    p1 <= p3 := Int.le_trans h1 h2

end ProstcamConceptSimplex
