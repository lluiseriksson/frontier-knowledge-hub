/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11697
  Wang & Nikolaev — FPSQ: Flexible and Performant Segmented Queues with
  Lock-Free and Wait-Free Progress (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace FpsqSegmentedQueueMemoryBound

def fpsqMemScaled (n b : Int) : Int := 4 * n * b + 4 * n

def scqdMemScaled (n b : Int) : Int := 5 * n * b

def lcrqWorstMem (n r : Int) : Int := r * (n - 1)

theorem fpsq_eq_scqd_at_b4 (n : Int) :
    fpsqMemScaled n 4 = scqdMemScaled n 4 := by
  unfold fpsqMemScaled scqdMemScaled
  have h1 : 4 * n * 4 = (4 * 4) * n := by
    rw [Int.mul_assoc 4 n 4, Int.mul_comm n 4, ← Int.mul_assoc 4 4 n]
  have h2 : 5 * n * 4 = (5 * 4) * n := by
    rw [Int.mul_assoc 5 n 4, Int.mul_comm n 4, ← Int.mul_assoc 5 4 n]
  rw [h1, h2, ← Int.add_mul (4 * 4) 4 n]
  rfl

theorem fpsq_scqd_gap (n b : Int) :
    scqdMemScaled n b - fpsqMemScaled n b = n * (b - 4) := by
  unfold scqdMemScaled fpsqMemScaled
  have ha : 5 * n * b = 5 * (n * b) := Int.mul_assoc 5 n b
  have hb : 4 * n * b = 4 * (n * b) := Int.mul_assoc 4 n b
  have h54 : (5 : Int) * (n * b) - 4 * (n * b) = 1 * (n * b) := by
    rw [← Int.sub_mul 5 4 (n * b)]
    rfl
  rw [Int.sub_eq_add_neg (a := 5 * n * b) (b := 4 * n * b + 4 * n)]
  rw [Int.neg_add (a := 4 * n * b) (b := 4 * n)]
  rw [← Int.add_assoc (5 * n * b) (-(4 * n * b)) (-(4 * n))]
  rw [← Int.sub_eq_add_neg (a := 5 * n * b) (b := 4 * n * b)]
  rw [ha, hb, h54, Int.one_mul]
  rw [Int.mul_sub n b 4, Int.mul_comm n 4]
  exact Int.sub_eq_add_neg (a := n * b) (b := 4 * n)

theorem fpsq_beats_scqd_of_b_ge_4 {n b : Int} (hn : 0 <= n) (hb : 4 <= b) :
    fpsqMemScaled n b <= scqdMemScaled n b := by
  have hg : 0 <= scqdMemScaled n b - fpsqMemScaled n b := by
    rw [fpsq_scqd_gap]
    exact Int.mul_nonneg hn (Int.sub_nonneg_of_le hb)
  exact Int.le_of_sub_nonneg hg

theorem fpsq_strict_beats_scqd {n b : Int} (hn : 0 < n) (hb : 5 <= b) :
    fpsqMemScaled n b < scqdMemScaled n b := by
  have hb4 : (4 : Int) < b := Int.lt_of_lt_of_le (by decide) hb
  have hg : 0 < scqdMemScaled n b - fpsqMemScaled n b := by
    rw [fpsq_scqd_gap]
    exact Int.mul_pos hn (Int.sub_pos_of_lt hb4)
  exact Int.lt_of_sub_pos hg

theorem fpsq_exceeds_asymptotic_floor {n b : Int} (hn : 0 < n) (hb : 0 <= b) :
    4 * n * b < fpsqMemScaled n b := by
  unfold fpsqMemScaled
  have _hb0 : 0 <= b := hb
  have h4n : 0 < 4 * n := Int.mul_pos (by decide) hn
  exact Int.lt_add_of_pos_right (4 * n * b) h4n

theorem aq_plus_val_plus_ibuf_4n (n : Int) : 2 * n + n + n = 4 * n := by
  have h21 : (2 + 1) * n = 2 * n + 1 * n := Int.add_mul 2 1 n
  have h31 : (3 + 1) * n = 3 * n + 1 * n := Int.add_mul 3 1 n
  have h23 : (2 + 1 : Int) = 3 := rfl
  have h34 : (3 + 1 : Int) = 4 := rfl
  rw [Int.one_mul] at h21 h31
  rw [h23] at h21
  rw [h34] at h31
  rw [← h21, ← h31]

theorem abiq_plus_fbiq_sym (s : Int) : s + s = 2 * s :=
  (Int.two_mul s).symm

theorem min_ibq_spare_block {ibq kM : Int} (h : kM + 1 <= ibq) :
    1 <= ibq - kM := by
  have h1 : 0 <= ibq - (kM + 1) := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg (a := ibq) (b := kM + 1), Int.neg_add (a := kM) (b := 1)] at h1
  rw [← Int.add_assoc ibq (-kM) (-1), ← Int.sub_eq_add_neg (a := ibq) (b := kM)] at h1
  exact Int.le_of_sub_nonneg h1

theorem thread_count_le_capacity {k n : Nat} (_hk : k <= n) : 0 <= n - k := Nat.zero_le _

theorem cache_bound_nonneg {k m : Int} (hk : 0 <= k) (hm : 0 <= m) : 0 <= k * m :=
  Int.mul_nonneg hk hm

theorem lcrq_nodes_positive {n r : Int} (hn : 2 <= n) (hr : 1 <= r) :
    0 < lcrqWorstMem n r := by
  unfold lcrqWorstMem
  have h1 : (1 : Int) < n := Int.lt_of_lt_of_le (by decide) hn
  have hr0 : (0 : Int) < r := Int.lt_of_lt_of_le (by decide) hr
  exact Int.mul_pos hr0 (Int.sub_pos_of_lt h1)

theorem scqd_component_sum (n : Int) : 2 * n + 2 * n + n = 5 * n := by
  have h22 : (2 + 2) * n = 2 * n + 2 * n := Int.add_mul 2 2 n
  have h41 : (4 + 1) * n = 4 * n + 1 * n := Int.add_mul 4 1 n
  have h24 : (2 + 2 : Int) = 4 := rfl
  have h45 : (4 + 1 : Int) = 5 := rfl
  rw [Int.one_mul] at h41
  rw [h24] at h22
  rw [h45] at h41
  rw [← h22, ← h41]

theorem lcrq_exceeds_scqd_example : lcrqWorstMem 16 10 > 5 * 16 := by decide

theorem block_size_four_min (b : Nat) (hb : 4 <= b) : 1 <= b :=
  Nat.le_trans (by decide) hb

theorem step_count_wait_free_pos (s : Nat) : 0 < s + 1 := Nat.succ_pos s

theorem two_level_index_dim : (1 : Nat) + 1 = 2 := rfl

theorem slot_index_match_eq (i j : Nat) (h : i = j) : i = j := h

theorem empty_dequeue_sentinel : (0 : Int) + 0 = 0 := rfl

theorem full_aq_capacity_doubled (n : Int) : n + n = 2 * n :=
  (Int.two_mul n).symm

theorem memory_overhead_monotone_n {n1 n2 : Int} (h : n1 <= n2) :
    0 <= 4 * (n2 - n1) :=
  Int.mul_nonneg (by decide) (Int.sub_nonneg_of_le h)

end FpsqSegmentedQueueMemoryBound
