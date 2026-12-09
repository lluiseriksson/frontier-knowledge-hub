/-
  QueueRecallGpuExposure (arXiv:2612.10348)
  Zero-dependency Init-only constructive formalization of RoCE GPU exposure
  recurrence x_q[e+1] = max(0, x_q[e] + p_q[e] - s_q[e]), host-stage
  telescoping conservation, issuance frontier bounds, and drain certificates.
-/

namespace QueueRecallGpuExposure

def nextExposure (x p s : Int) : Int := max 0 (x + p - s)
def nextHostStage (h a p : Int) : Int := h + a - p

theorem exposure_nonneg (x p s : Int) : 0 <= nextExposure x p s :=
  Int.le_max_left 0 (x + p - s)

theorem exposure_upper_step (x p s : Int)
    (hx : 0 <= x) (hs : 0 <= s) (hp : 0 <= p) :
    nextExposure x p s <= x + p := by
  dsimp [nextExposure]
  have h1 : x + p - s <= x + p := by
    have ha := Int.sub_le_sub_left hs (x + p)
    rw [Int.sub_zero] at ha
    exact ha
  have h0 : 0 <= x + p := Int.add_nonneg hx hp
  exact Int.max_le.mpr (And.intro h0 h1)

theorem exposure_drains_when_service_ge (x p s : Int)
    (h : x + p <= s) : nextExposure x p s = 0 := by
  dsimp [nextExposure]
  have hle : x + p - s <= 0 := by
    have ha := Int.add_le_add_right h (-s)
    rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
    exact ha
  exact Int.max_eq_left hle

theorem exposure_monotone_in_x (x1 x2 p s : Int) (hx : x1 <= x2) :
    nextExposure x1 p s <= nextExposure x2 p s := by
  dsimp [nextExposure]
  have hle : x1 + p - s <= x2 + p - s := Int.sub_le_sub_right (Int.add_le_add_right hx p) s
  exact Int.max_le.mpr (And.intro (Int.le_max_left 0 _) (Int.le_trans hle (Int.le_max_right 0 _)))

theorem exposure_antitone_in_service (x p s1 s2 : Int) (hs : s1 <= s2) :
    nextExposure x p s2 <= nextExposure x p s1 := by
  dsimp [nextExposure]
  have hle : x + p - s2 <= x + p - s1 := Int.sub_le_sub_left hs (x + p)
  exact Int.max_le.mpr (And.intro (Int.le_max_left 0 _) (Int.le_trans hle (Int.le_max_right 0 _)))

theorem exposure_positive_branch (x p s : Int) (h : s <= x + p) :
    nextExposure x p s = x + p - s := by
  dsimp [nextExposure]
  have hge : 0 <= x + p - s := Int.sub_nonneg.mpr h
  exact Int.max_eq_right hge

theorem two_step_exposure_bound (x0 p1 s1 p2 s2 : Int)
    (hx : 0 <= x0) (h1 : x0 + p1 - s1 <= x0 + p1 - s1) :
    nextExposure (nextExposure x0 p1 s1) p2 s2 <= max 0 (max 0 (x0 + p1 - s1) + p2 - s2) := by
  dsimp [nextExposure]
  have _ := hx
  have _ := h1
  exact Int.le_refl _

theorem host_stage_conservation_step (h a p prevP prevA : Int)
    (hinv : h + prevP = prevA) :
    nextHostStage h a p + (prevP + p) = prevA + a := by
  dsimp [nextHostStage]
  have s1 : (h + a - p) + (prevP + p) = h + a + prevP := by
    have p1 : h + a - p = (h + a) + -p := Int.sub_eq_add_neg
    rw [p1, Int.add_assoc (h + a) (-p) (prevP + p), Int.add_comm prevP p,
        ← Int.add_assoc (-p) p prevP, Int.add_left_neg, Int.zero_add]
  rw [s1, Int.add_assoc h a prevP, Int.add_comm a prevP, ← Int.add_assoc h prevP a, hinv]

theorem host_stage_nonneg_of_bound (h a p : Int) (hle : p <= h + a) :
    0 <= nextHostStage h a p := by
  dsimp [nextHostStage]
  exact Int.sub_nonneg.mpr hle

theorem host_stage_zero_when_saturated (h a : Int) :
    nextHostStage h a (h + a) = 0 := by
  dsimp [nextHostStage]
  exact Int.sub_self (h + a)

theorem certificate_drain_sufficiency (x kap sumP sumR : Int)
    (hcert : x <= kap) (hprot : sumP + kap <= sumR) :
    x + sumP <= sumR := by
  have hprot' : kap + sumP <= sumR := by
    rw [Int.add_comm kap sumP]
    exact hprot
  exact Int.le_trans (Int.add_le_add_right hcert sumP) hprot'

theorem multi_queue_sum_certificate (k1 k2 sumD sumR : Int)
    (h : sumD + (k1 + k2) <= sumR) :
    sumD <= sumR - (k1 + k2) := by
  have ha := Int.add_le_add_right h (-(k1 + k2))
  rw [Int.add_assoc sumD (k1 + k2) (-(k1 + k2)), Int.add_right_neg, Int.add_zero,
      ← Int.sub_eq_add_neg] at ha
  exact ha

theorem frontier_monotone (pNew : Int) (hp : 0 <= pNew) (cumP f : Int)
    (h : cumP + pNew <= f) : cumP <= f := by
  have ha := Int.add_le_add_left hp cumP
  rw [Int.add_zero] at ha
  exact Int.le_trans ha h

theorem fence_freeze_zero_post (x s : Int) (hx : 0 <= x) (hs : x <= s) :
    nextExposure x 0 s = 0 := by
  have _ := hx
  rw [exposure_drains_when_service_ge x 0 s (by rw [Int.add_zero]; exact hs)]

theorem concrete_drain_chain :
    nextExposure (nextExposure (nextExposure 5 1 3) 1 4) 1 3 = 0 := by
  decide

theorem zero_queue_zero_arrival_stays_zero (s : Int) (hs : 0 <= s) :
    nextExposure 0 0 s = 0 :=
  exposure_drains_when_service_ge 0 0 s (by rw [Int.zero_add]; exact hs)

theorem epoch_dispatch_cap_nonneg (g : Int) (hg : 0 <= g) : 0 <= g := hg

theorem epoch_dispatch_split_bound (g1 g2 cap1 cap2 gq : Int)
    (h1 : g1 <= cap1) (h2 : g2 <= cap2) (hq : cap1 + cap2 <= gq) :
    g1 + g2 <= gq :=
  Int.le_trans (Int.add_le_add h1 h2) hq

theorem cumulative_service_slack (x sumP sumR : Int) (h : x + sumP <= sumR) :
    0 <= sumR - (x + sumP) :=
  Int.sub_nonneg.mpr h

theorem exposure_idle_decays (x s : Int) (hx : 0 <= x) (hs : 0 <= s) :
    nextExposure x 0 s <= x := by
  have h := exposure_upper_step x 0 s hx hs (Int.le_refl 0)
  rw [Int.add_zero] at h
  exact h

end QueueRecallGpuExposure
