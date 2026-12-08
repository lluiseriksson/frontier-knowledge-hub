namespace TropicalSerialProductionThroughput

/-- Tropical max-plus job completion `max s1 s2 + tau`. -/
def basComplete (dPrevStation dPrevJob tau : Int) : Int :=
  (if dPrevStation <= dPrevJob then dPrevJob else dPrevStation) + tau

/-- Normalized throughput ceiling excess `rBottleneck - thActual`. -/
def throughputSlack (rB th : Int) : Int := rB - th

/-- Two-element max helper matching BAS/BBS departure operators. -/
def max2 (a b : Int) : Int := if a <= b then b else a

theorem max2_comm (a b : Int) : max2 a b = max2 b a := by
  dsimp [max2]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h2 h1
  · rfl
  · rfl
  · next h1 h2 =>
      have hba : b <= a := Int.le_of_lt (Int.not_le.mp h1)
      exact absurd hba h2

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  dsimp [max2]
  split
  · next h => exact h
  · exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  dsimp [max2]
  split
  · exact Int.le_refl b
  · next h => exact Int.le_of_lt (Int.not_le.mp h)

theorem max2_shift (a b c : Int) : max2 (a + c) (b + c) = max2 a b + c := by
  dsimp [max2]
  split <;> split
  · rfl
  · next h1 h2 => exact absurd (Int.le_of_add_le_add_right (a := a) (b := c) (c := b) h1) h2
  · next h1 h2 => exact absurd (Int.add_le_add_right h2 c) h1
  · rfl

theorem basComplete_monotone_tau {s1 s2 t1 t2 : Int} (ht : t1 <= t2) :
    basComplete s1 s2 t1 <= basComplete s1 s2 t2 := by
  dsimp [basComplete]
  exact Int.add_le_add_left ht _

theorem basComplete_ge_station {dPrevStation dPrevJob tau : Int} (ht : 0 <= tau) :
    dPrevStation <= basComplete dPrevStation dPrevJob tau := by
  dsimp [basComplete]
  have h1 : dPrevStation <= if dPrevStation <= dPrevJob then dPrevJob else dPrevStation :=
    max2_ge_left dPrevStation dPrevJob
  have h2 := Int.add_le_add_left ht (if dPrevStation <= dPrevJob then dPrevJob else dPrevStation)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem basComplete_ge_job {dPrevStation dPrevJob tau : Int} (ht : 0 <= tau) :
    dPrevJob <= basComplete dPrevStation dPrevJob tau := by
  dsimp [basComplete]
  have h1 : dPrevJob <= if dPrevStation <= dPrevJob then dPrevJob else dPrevStation :=
    max2_ge_right dPrevStation dPrevJob
  have h2 := Int.add_le_add_left ht (if dPrevStation <= dPrevJob then dPrevJob else dPrevStation)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem throughputSlack_nonneg {rB th : Int} (h : th <= rB) :
    0 <= throughputSlack rB th := by
  dsimp [throughputSlack]
  exact Int.sub_nonneg.mpr h

theorem throughputSlack_saturated (rB : Int) : throughputSlack rB rB = 0 := by
  dsimp [throughputSlack]
  exact Int.sub_self rB

theorem bottleneck_makespan_lower {n _k bMax _muSum : Int}
    (hb : 0 <= bMax) (hn : 1 <= n) : 0 <= (n - 1) * bMax := by
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hn) hb

theorem conwip_wip_cap_pos {w : Nat} (hw : 1 <= w) : 0 < w := hw

theorem buffer_index_offset_pos {b : Nat} : 0 < b + 1 := Nat.succ_pos b

theorem serial_station_count_pos {k : Nat} (hk : 1 <= k) : 0 < k := hk

theorem makespan_sum_assoc (a b c : Int) : a + b + c = a + (b + c) := Int.add_assoc a b c

theorem bbs_tri_max_ge_last (a b c : Int) : c <= max2 (max2 a b) c := max2_ge_right (max2 a b) c

theorem departure_monotone_advance (d t : Int) (ht : 0 <= t) : d <= d + t := by
  have h1 := Int.add_le_add_left ht d
  rw [Int.add_zero] at h1
  exact h1

theorem transformer_horizon_jobs_pos {n : Nat} (hn : 1 <= n) : 0 < n := hn

theorem processing_variance_nonneg (t mu : Int) : 0 <= (t - mu) * (t - mu) := by
  cases Int.le_total 0 (t - mu) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(t - mu) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem line_efficiency_ratio_gap {num den : Int} (h : num <= den) : 0 <= den - num :=
  Int.sub_nonneg.mpr h

theorem conwip_loop_return_advance (j : Nat) : j < j + 1 := Nat.lt_succ_self j

end TropicalSerialProductionThroughput
