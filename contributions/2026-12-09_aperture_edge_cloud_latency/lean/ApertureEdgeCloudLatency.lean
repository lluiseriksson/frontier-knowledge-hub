/-
  arXiv:2612.10795 — Aperture Edge-Cloud SLA Latency Budget & Routing Accuracy Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ApertureEdgeCloudLatency

def remLatency (tDev tUp tRem : Int) : Int := tDev + tUp + tRem

def totalLatency (tEl tDev tUp tRem : Int) : Int := tEl + remLatency tDev tUp tRem

def slaSlack (budget tEl tDev tUp tRem : Int) : Int := budget - totalLatency tEl tDev tUp tRem

def routeScore (c tau aC aF : Int) : Int := if _ : tau <= c then aC else aF

theorem remLatency_nonneg {d u r : Int} (hd : 0 <= d) (hu : 0 <= u) (hr : 0 <= r) :
    0 <= remLatency d u r := Int.add_nonneg (Int.add_nonneg hd hu) hr

theorem remLatency_ge_dev {d u r : Int} (hu : 0 <= u) (hr : 0 <= r) : d <= remLatency d u r := by
  unfold remLatency
  have h := Int.add_le_add_left (Int.add_nonneg hu hr) d
  rw [Int.add_zero] at h
  rw [Int.add_assoc d u r]
  exact h

theorem remLatency_ge_rem {d u r : Int} (hd : 0 <= d) (hu : 0 <= u) : r <= remLatency d u r := by
  unfold remLatency
  have h := Int.add_le_add_right (Int.add_nonneg hd hu) r
  rw [Int.zero_add] at h
  exact h

theorem remLatency_mono {d1 d2 u1 u2 r1 r2 : Int} (hd : d1 <= d2) (hu : u1 <= u2) (hr : r1 <= r2) :
    remLatency d1 u1 r1 <= remLatency d2 u2 r2 :=
  Int.add_le_add (Int.add_le_add hd hu) hr

theorem remLatency_zero : remLatency 0 0 0 = 0 := rfl

theorem totalLatency_ge_elapsed {e d u r : Int} (hd : 0 <= d) (hu : 0 <= u) (hr : 0 <= r) :
    e <= totalLatency e d u r := by
  unfold totalLatency
  have h := Int.add_le_add_left (remLatency_nonneg hd hu hr) e
  rw [Int.add_zero] at h
  exact h

theorem totalLatency_mono {e1 e2 d1 d2 u1 u2 r1 r2 : Int}
    (he : e1 <= e2) (hd : d1 <= d2) (hu : u1 <= u2) (hr : r1 <= r2) :
    totalLatency e1 d1 u1 r1 <= totalLatency e2 d2 u2 r2 :=
  Int.add_le_add he (remLatency_mono hd hu hr)

theorem totalLatency_zero_elapsed (d u r : Int) : totalLatency 0 d u r = remLatency d u r :=
  Int.zero_add (remLatency d u r)

theorem slaSlack_nonneg_of_feasible {b e d u r : Int} (h : totalLatency e d u r <= b) :
    0 <= slaSlack b e d u r := Int.sub_nonneg_of_le h

theorem slaSlack_feasible_of_nonneg {b e d u r : Int} (h : 0 <= slaSlack b e d u r) :
    totalLatency e d u r <= b := Int.le_of_sub_nonneg h

theorem slaSlack_mono_budget {b1 b2 e d u r : Int} (hb : b1 <= b2) :
    slaSlack b1 e d u r <= slaSlack b2 e d u r := Int.sub_le_sub_right hb (totalLatency e d u r)

theorem slaSlack_anti_elapsed {b e1 e2 d u r : Int} (he : e1 <= e2) :
    slaSlack b e2 d u r <= slaSlack b e1 d u r := by
  unfold slaSlack
  have ht := Int.add_le_add_right he (remLatency d u r)
  rw [@Int.sub_eq_add_neg b _, @Int.sub_eq_add_neg b _]
  exact Int.add_le_add_left (Int.neg_le_neg ht) b

theorem slaSlack_anti_rem {b e d1 d2 u1 u2 r1 r2 : Int} (hd : d1 <= d2) (hu : u1 <= u2) (hr : r1 <= r2) :
    slaSlack b e d2 u2 r2 <= slaSlack b e d1 u1 r1 := by
  unfold slaSlack
  have ht := Int.add_le_add_left (remLatency_mono hd hu hr) e
  rw [@Int.sub_eq_add_neg b _, @Int.sub_eq_add_neg b _]
  exact Int.add_le_add_left (Int.neg_le_neg ht) b

theorem routeScore_ge_cloud {c tau aC aF : Int} (h : aF <= aC) : aF <= routeScore c tau aC aF := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc]; exact h
  | isFalse hc => rw [dite_eq_right hc]; exact Int.le_refl aF

theorem routeScore_ge_edge {c tau aC aF : Int} (h : aC <= aF) : aC <= routeScore c tau aC aF := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc]; exact Int.le_refl aC
  | isFalse hc => rw [dite_eq_right hc]; exact h

theorem routeScore_le_cloud {c tau aC aF : Int} (h : aF <= aC) : routeScore c tau aC aF <= aC := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc]; exact Int.le_refl aC
  | isFalse hc => rw [dite_eq_right hc]; exact h

theorem routeScore_le_edge {c tau aC aF : Int} (h : aC <= aF) : routeScore c tau aC aF <= aF := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc]; exact h
  | isFalse hc => rw [dite_eq_right hc]; exact Int.le_refl aF

theorem routeScore_equal_accs (c tau a : Int) : routeScore c tau a a = a := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc]
  | isFalse hc => rw [dite_eq_right hc]

theorem routeScore_mono {c tau a1 a2 f1 f2 : Int} (ha : a1 <= a2) (hf : f1 <= f2) :
    routeScore c tau a1 f1 <= routeScore c tau a2 f2 := by
  unfold routeScore
  match (inferInstance : Decidable (tau <= c)) with
  | isTrue hc => rw [dite_eq_left hc, dite_eq_left hc]; exact ha
  | isFalse hc => rw [dite_eq_right hc, dite_eq_right hc]; exact hf

theorem routeScore_high_conf {c tau aC aF : Int} (hc : tau <= c) : routeScore c tau aC aF = aC := by
  unfold routeScore
  rw [dite_eq_left hc]

end ApertureEdgeCloudLatency
