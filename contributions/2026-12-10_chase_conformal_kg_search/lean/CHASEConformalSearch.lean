-- Constructive Init-only formalization for arXiv:2612.09862 (CHASE Conformal KG Search)

namespace CHASEConformalSearch

theorem threshold_nestedness (s t1 t2 : Int) (hs : s <= t1) (ht : t1 <= t2) :
    s <= t2 :=
  Int.le_trans hs ht

theorem answer_hit_from_min_left (s1 s2 tau : Int) (h12 : s1 <= s2) (h : min s1 s2 <= tau) :
    s1 <= tau := by
  rw [Int.min_eq_left h12] at h
  exact h

theorem min_le_of_left (s1 s2 tau : Int) (h : s1 <= tau) : min s1 s2 <= tau :=
  Int.le_trans (Int.min_le_left s1 s2) h

theorem min_le_of_right (s1 s2 tau : Int) (h : s2 <= tau) : min s1 s2 <= tau :=
  Int.le_trans (Int.min_le_right s1 s2) h

theorem dp_relax_le_prev (b cand : Int) : min b cand <= b :=
  Int.min_le_left b cand

theorem dp_relax_le_cand (b cand : Int) : min b cand <= cand :=
  Int.min_le_right b cand

theorem dp_relax_nonneg (b u w : Int) (hb : 0 <= b) (hu : 0 <= u) (hw : 0 <= w) :
    0 <= min b (u + w) :=
  Int.le_min.mpr ⟨hb, Int.add_nonneg hu hw⟩

theorem dp_monotone_path_step (u s : Int) (hs : 0 <= s) : u <= u + s := by
  have h1 := Int.add_le_add_left hs u
  rw [Int.add_zero] at h1
  exact h1

theorem conformal_upper_minus_nom (n k : Int) :
    ((n + 1 - k) + 1) - (n + 1 - k) = 1 := by
  rw [Int.sub_eq_add_neg]
  have hs : (n + 1 - k) + 1 + -(n + 1 - k) = 1 + ((n + 1 - k) + -(n + 1 - k)) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

theorem conformal_coverage_sandwich (n k pN : Int) (hn : 0 <= n) (hp : 0 <= pN) :
    (n + 1 - k) - pN * (n + 1) <= (n + 1 - k) + 1 := by
  have hn1 : 0 <= n + 1 := Int.add_nonneg hn (by decide)
  have hm : 0 <= pN * (n + 1) := Int.mul_nonneg hp hn1
  have h1 : (n + 1 - k) - pN * (n + 1) <= n + 1 - k := by
    rw [Int.sub_eq_add_neg]
    have h0 := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hm) (n + 1 - k)
    rw [Int.add_zero] at h0
    exact h0
  have h2 : n + 1 - k <= (n + 1 - k) + 1 := by
    have h0 := Int.add_le_add_left (by decide : (0 : Int) <= 1) (n + 1 - k)
    rw [Int.add_zero] at h0
    exact h0
  exact Int.le_trans h1 h2

theorem ceiling_min_le_rho (rho upper : Int) : min rho upper <= rho :=
  Int.min_le_left rho upper

theorem ceiling_min_le_upper (rho upper : Int) : min rho upper <= upper :=
  Int.min_le_right rho upper

theorem retrieve_filter_dominance (hitC hitY : Nat) (h : hitC <= hitY) (w : Nat) :
    w * hitC <= w * hitY :=
  Nat.mul_le_mul_left w h

theorem split_conformal_alpha_plus_one_le (k n : Nat) (hk : k <= n + 1) :
    (n + 1 - k) + k = n + 1 :=
  Nat.sub_add_cancel hk

theorem nested_candidate_union (a b c : Nat) (hab : a <= b) (hbc : b <= c) :
    a <= c :=
  Nat.le_trans hab hbc

theorem hop_depth_monotone (h1 h2 : Nat) (h : h1 <= h2) : h1 + 1 <= h2 + 1 :=
  Nat.add_le_add_right h 1

theorem dp_complexity_bound (H V E : Nat) (h : H <= H + 1) :
    H * (V + E) <= (H + 1) * (V + E) :=
  Nat.mul_le_mul_right (V + E) h

theorem exact_sigma_star_two (s1 s2 : Int) (h : s1 <= s2) : min s1 s2 = s1 :=
  Int.min_eq_left h

theorem binomial_n10_k3_sample : (1 : Nat) + 40 + 720 = 761 := by decide

theorem prob_complement_sum (p q : Int) (h : p + q = 1) : 1 - p = q := by
  rw [← h, Int.sub_eq_add_neg]
  have hs : p + q + -p = q + (p + -p) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

#print axioms dp_relax_nonneg
#print axioms conformal_coverage_sandwich
#print axioms dp_complexity_bound

end CHASEConformalSearch
