/-
  arXiv:2612.10648 — ACMAudio: CFG Affine Guidance & Conditional Flow Matching
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CfmClassifierFreeGuidance

def cfgVel (v0 v1 s : Int) : Int := v0 + s * (v1 - v0)
def flowPath (x0 x1 t d : Int) : Int := (d - t) * x0 + t * x1
def repaLoss (lCfm lam lRepa : Int) : Int := lCfm + lam * lRepa

theorem cfg_at_zero (v0 v1 : Int) : cfgVel v0 v1 0 = v0 := by
  unfold cfgVel
  rw [Int.zero_mul (v1 - v0), Int.add_zero]

theorem cfg_at_one (v0 v1 : Int) : cfgVel v0 v1 1 = v1 := by
  unfold cfgVel
  rw [Int.one_mul (v1 - v0)]
  have hs : v1 - v0 = v1 + -v0 := Int.sub_eq_add_neg
  rw [hs, Int.add_comm v1 (-v0), ← Int.add_assoc v0 (-v0) v1, Int.add_right_neg, Int.zero_add]

theorem cfg_affine_equiv (v0 v1 s : Int) :
    cfgVel v0 v1 s = (1 - s) * v0 + s * v1 := by
  unfold cfgVel
  rw [Int.mul_sub s v1 v0, Int.sub_mul 1 s v0, Int.one_mul v0]
  have h1 : v0 + (s * v1 - s * v0) = v0 + (s * v1 + -(s * v0)) := by
    have hs : s * v1 - s * v0 = s * v1 + -(s * v0) := Int.sub_eq_add_neg
    rw [hs]
  have h2 : (v0 - s * v0) + s * v1 = (v0 + -(s * v0)) + s * v1 := by
    have hs : v0 - s * v0 = v0 + -(s * v0) := Int.sub_eq_add_neg
    rw [hs]
  rw [h1, h2, Int.add_comm (s * v1) (-(s * v0)), ← Int.add_assoc v0 (-(s * v0)) (s * v1)]

theorem cfg_diff_scales (v0 v1 s : Int) : cfgVel v0 v1 s - v0 = s * (v1 - v0) := by
  unfold cfgVel
  rw [Int.add_comm v0 (s * (v1 - v0)), Int.add_sub_cancel]

theorem cfg_monotone_s {v0 v1 s1 s2 : Int} (hs : s1 <= s2) (hv : v0 <= v1) :
    cfgVel v0 v1 s1 <= cfgVel v0 v1 s2 := by
  unfold cfgVel
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hs (Int.sub_nonneg.mpr hv)) v0

theorem flow_path_at_zero (x0 x1 d : Int) : flowPath x0 x1 0 d = d * x0 := by
  unfold flowPath
  have h0 : -(0 : Int) = 0 := rfl
  have hs : d - 0 = d + -(0 : Int) := Int.sub_eq_add_neg
  rw [hs, h0, Int.add_zero, Int.zero_mul x1, Int.add_zero]

theorem flow_path_at_end (x0 x1 d : Int) : flowPath x0 x1 d d = d * x1 := by
  unfold flowPath
  rw [Int.sub_self d, Int.zero_mul x0, Int.zero_add]

theorem flow_path_diff (x0 x1 t d : Int) :
    flowPath x0 x1 t d - d * x0 = t * (x1 - x0) := by
  unfold flowPath
  rw [Int.sub_mul d t x0, Int.mul_sub t x1 x0]
  have hs1 : d * x0 - t * x0 = d * x0 + -(t * x0) := Int.sub_eq_add_neg
  have hs2 : t * x1 - t * x0 = t * x1 + -(t * x0) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.add_assoc (d * x0) (-(t * x0)) (t * x1), Int.add_comm (-(t * x0)) (t * x1)]
  rw [Int.add_comm (d * x0) (t * x1 + -(t * x0)), Int.add_sub_cancel]

theorem flow_path_monotone_t {x0 x1 t1 t2 d : Int} (ht : t1 <= t2) (hx : x0 <= x1) :
    flowPath x0 x1 t1 d <= flowPath x0 x1 t2 d := by
  have h1 : flowPath x0 x1 t1 d = d * x0 + t1 * (x1 - x0) := by
    have heq := flow_path_diff x0 x1 t1 d
    have heq2 := congrArg (fun z => d * x0 + z) heq
    have hs : flowPath x0 x1 t1 d - d * x0 = flowPath x0 x1 t1 d + -(d * x0) := Int.sub_eq_add_neg
    rw [hs, Int.add_comm (flowPath x0 x1 t1 d) (-(d * x0)), ← Int.add_assoc (d * x0) (-(d * x0)) (flowPath x0 x1 t1 d)] at heq2
    rw [Int.add_right_neg, Int.zero_add] at heq2
    exact heq2
  have h2 : flowPath x0 x1 t2 d = d * x0 + t2 * (x1 - x0) := by
    have heq := flow_path_diff x0 x1 t2 d
    have heq2 := congrArg (fun z => d * x0 + z) heq
    have hs : flowPath x0 x1 t2 d - d * x0 = flowPath x0 x1 t2 d + -(d * x0) := Int.sub_eq_add_neg
    rw [hs, Int.add_comm (flowPath x0 x1 t2 d) (-(d * x0)), ← Int.add_assoc (d * x0) (-(d * x0)) (flowPath x0 x1 t2 d)] at heq2
    rw [Int.add_right_neg, Int.zero_add] at heq2
    exact heq2
  rw [h1, h2]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ht (Int.sub_nonneg.mpr hx)) (d * x0)

theorem repa_loss_nonneg {lCfm lam lRepa : Int} (hc : 0 <= lCfm) (hl : 0 <= lam) (hr : 0 <= lRepa) :
    0 <= repaLoss lCfm lam lRepa := by
  unfold repaLoss
  exact Int.add_nonneg hc (Int.mul_nonneg hl hr)

theorem repa_loss_ge_cfm {lCfm lam lRepa : Int} (hl : 0 <= lam) (hr : 0 <= lRepa) :
    lCfm <= repaLoss lCfm lam lRepa := by
  unfold repaLoss
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hl hr)

theorem repa_loss_monotone_lam {lCfm lam1 lam2 lRepa : Int} (hl : lam1 <= lam2) (hr : 0 <= lRepa) :
    repaLoss lCfm lam1 lRepa <= repaLoss lCfm lam2 lRepa := by
  unfold repaLoss
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hr) lCfm

theorem repa_zero_lam (lCfm lRepa : Int) : repaLoss lCfm 0 lRepa = lCfm := by
  unfold repaLoss
  rw [Int.zero_mul lRepa, Int.add_zero]

theorem modal_fuse_add (ev er et : Int) : (ev + er) + et = ev + (er + et) :=
  Int.add_assoc ev er et

theorem cls_token_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a + b :=
  Int.add_nonneg ha hb

theorem cfm_vel_error_sq_nonneg (vp vt : Int) : 0 <= (vp - vt) * (vp - vt) := by
  rcases Int.le_total 0 (vp - vt) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(vp - vt) := Int.neg_nonneg.mpr h
    have heq : (vp - vt) * (vp - vt) = (-(vp - vt)) * (-(vp - vt)) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem cfm_zero_matching_error (v : Int) : (v - v) * (v - v) = 0 := by
  rw [Int.sub_self v, Int.zero_mul]

theorem sync_lag_nonneg {tRef tGen : Int} (h : tRef <= tGen) : 0 <= tGen - tRef :=
  Int.sub_nonneg.mpr h

theorem temporal_align_shift (a b s : Int) : (a + s) - (b + s) = a - b := by
  have ha : (a + s) - (b + s) = (a + s) + -(b + s) := Int.sub_eq_add_neg
  have hb : a - b = a + -b := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a s (-b + -s)]
  rw [Int.add_comm (-b) (-s), ← Int.add_assoc s (-s) (-b), Int.add_right_neg, Int.zero_add]

theorem audio_video_sync_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end CfmClassifierFreeGuidance
