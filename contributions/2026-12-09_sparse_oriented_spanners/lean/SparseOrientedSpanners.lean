-- SparseOrientedSpanners.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09975

namespace SparseOrientedSpanners

def spannerCycleCleared (s t eps : Int) : Int :=
  6 * (t + eps) + t * (s + 4)

def spannerTargetCleared (s t eps : Int) : Int :=
  t * s + (10 * t + 6 * eps)

def wspdPerimNum (_s pq : Int) : Int :=
  2 * pq + (4 * pq + 2 * pq + 2 * pq)

def minCycleLower (pq : Int) : Int := 2 * pq

def triInequalityGap (a b c : Int) : Int := a + b - c

theorem spannerCycleCleared_eq_target (s t eps : Int) :
    spannerCycleCleared s t eps = spannerTargetCleared s t eps := by
  dsimp [spannerCycleCleared, spannerTargetCleared]
  rw [Int.mul_add, Int.mul_add]
  have h10 : 6 * t + t * 4 = 10 * t := by
    rw [Int.mul_comm t 4, ← Int.add_mul]
    have c10 : (6 : Int) + 4 = 10 := rfl
    rw [c10]
  have ha : 6 * t + 6 * eps + (t * s + t * 4) =
      t * s + ((6 * t + t * 4) + 6 * eps) := by ac_rfl
  rw [ha, h10]

theorem spanner_eps_threshold (s t eps : Int) (h : 10 * t + 6 * eps <= eps * s) :
    spannerCycleCleared s t eps <= (t + eps) * s := by
  rw [spannerCycleCleared_eq_target]
  dsimp [spannerTargetCleared]
  rw [Int.add_mul]
  exact Int.add_le_add_left h (t * s)

theorem wspdPerimNum_eq_sum (s pq : Int) :
    wspdPerimNum s pq = 2 * pq + 8 * pq := by
  dsimp [wspdPerimNum]
  have h8 : 4 * pq + 2 * pq + 2 * pq = 8 * pq := by
    rw [← Int.add_mul, ← Int.add_mul]
    have c8 : (4 : Int) + 2 + 2 = 8 := rfl
    rw [c8]
  rw [h8]

theorem wspd_cleared_perim_identity (s pq : Int) :
    2 * s * pq + 8 * pq = (s + 4) * (2 * pq) := by
  rw [Int.add_mul, ← Int.mul_assoc 4 2 pq]
  have c8 : (4 : Int) * 2 = 8 := rfl
  have ha : 2 * s * pq = s * (2 * pq) := by ac_rfl
  rw [c8, ha]

theorem wspd_two_times_three_eq_six (t eps : Int) :
    2 * (t + eps) * 3 = 6 * (t + eps) := by
  have c6 : (2 : Int) * 3 = 6 := rfl
  rw [Int.mul_comm (2 * (t + eps)) 3, ← Int.mul_assoc 3 2 (t + eps)]
  have c32 : (3 : Int) * 2 = 6 := rfl
  rw [c32]

theorem triInequalityGap_nonneg (a b c : Int) (h : c <= a + b) :
    0 <= triInequalityGap a b c :=
  Int.sub_nonneg.mpr h

theorem minCycleLower_le_tri_perim (pq ab bc : Int) (ht : pq <= ab + bc) :
    minCycleLower pq <= pq + ab + bc := by
  dsimp [minCycleLower]
  have h2 : 2 * pq = pq + pq := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2, Int.add_assoc pq ab bc]
  exact Int.add_le_add_left ht pq

theorem odil_ge_one_cleared (cLen dStar : Int) (h : dStar <= cLen) :
    0 <= cLen - dStar :=
  Int.sub_nonneg.mpr h

theorem metric_symm_gap (dxy dyx : Int) (h : dxy = dyx) :
    dxy - dyx = 0 := by
  rw [h, Int.sub_self]

theorem metric_wspd_split_monotone (c1 c2 d : Int) (h : c1 <= c2) :
    c1 + d <= c2 + d :=
  Int.add_le_add_right h d

theorem spanner_zero_t_pure_eps (s eps : Int) :
    spannerTargetCleared s 0 eps = 6 * eps := by
  dsimp [spannerTargetCleared]
  rw [Int.zero_mul, Int.zero_add, Int.zero_add]

theorem spanner_exact_tight_s (t eps s : Int) (ht : 10 * t + 6 * eps = eps * s) :
    spannerCycleCleared s t eps = (t + eps) * s := by
  rw [spannerCycleCleared_eq_target]
  dsimp [spannerTargetCleared]
  rw [ht, Int.add_mul]

theorem spanner_dilation_monotone_s (s1 s2 t eps : Int) (ht : 0 <= t) (hs : s1 <= s2) :
    spannerTargetCleared s1 t eps <= spannerTargetCleared s2 t eps := by
  dsimp [spannerTargetCleared]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hs ht) (10 * t + 6 * eps)

theorem spanner_dilation_gap_pos (s1 s2 t eps : Int) (ht : 0 < t) (hs : s1 < s2) :
    spannerTargetCleared s1 t eps < spannerTargetCleared s2 t eps := by
  dsimp [spannerTargetCleared]
  exact Int.add_lt_add_right (Int.mul_lt_mul_of_pos_left hs ht) (10 * t + 6 * eps)

theorem three_segment_cycle_sum (w1 w2 w3 b1 b2 b3 : Int)
    (h1 : w1 <= b1) (h2 : w2 <= b2) (h3 : w3 <= b3) :
    w1 + w2 + w3 <= b1 + b2 + b3 :=
  Int.add_le_add (Int.add_le_add h1 h2) h3

theorem spanner_threshold_pos (t eps : Int) (ht : 0 <= t) (heps : 0 < eps) :
    0 < 10 * t + 6 * eps := by
  have h1 : 0 <= 10 * t := Int.mul_nonneg (by decide) ht
  have h2 : 0 < 6 * eps := Int.mul_pos (by decide) heps
  have ha := Int.add_le_add_right h1 (6 * eps)
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le h2 ha

theorem oriented_path_cat_bound (p1 p2 s1 s2 : Int) (h1 : p1 <= s1) (h2 : p2 <= s2) :
    p1 + p2 <= s1 + s2 :=
  Int.add_le_add h1 h2

theorem doubling_half_radius_monotone (r : Int) (hr : 0 <= r) :
    r <= 2 * r := by
  have h2 : 2 * r = r + r := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2]
  simpa [Int.add_zero] using Int.add_le_add_left hr r

theorem spanner_s_t1_eps1 : 10 * (1 : Int) + 6 * 1 = 16 := rfl

theorem spanner_cycle_nonneg_of_pos (s t eps : Int) (hs : 0 <= s) (ht : 0 <= t) (heps : 0 <= eps) :
    0 <= spannerTargetCleared s t eps := by
  dsimp [spannerTargetCleared]
  exact Int.add_nonneg (Int.mul_nonneg ht hs)
    (Int.add_nonneg (Int.mul_nonneg (by decide) ht) (Int.mul_nonneg (by decide) heps))

end SparseOrientedSpanners
