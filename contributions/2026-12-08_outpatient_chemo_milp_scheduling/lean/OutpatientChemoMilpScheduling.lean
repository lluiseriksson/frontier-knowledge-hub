namespace OutpatientChemoMilpScheduling

/-- Big-M deactivation margin `M * (2 - zi - zj)`. -/
def bigMSlack (bigM zi zj : Int) : Int := bigM * (2 - zi - zj)

/-- Treatment horizon span between days `dEnd - dStart`. -/
def seriesSpan (dEnd dStart : Int) : Int := dEnd - dStart

/-- Nurse overload excess above half-chair threshold `2 * load - mu * cap`. -/
def nurseExcess2 (load mu cap : Int) : Int := 2 * load - mu * cap

theorem bigMSlack_both_active (bigM : Int) : bigMSlack bigM 1 1 = 0 := by
  dsimp [bigMSlack]
  exact Int.mul_zero bigM

theorem bigMSlack_both_inactive (bigM : Int) : bigMSlack bigM 0 0 = 2 * bigM := by
  dsimp [bigMSlack]
  exact Int.mul_comm bigM 2

theorem bigMSlack_one_active_left (bigM : Int) : bigMSlack bigM 1 0 = bigM := by
  dsimp [bigMSlack]
  exact Int.mul_one bigM

theorem bigMSlack_one_active_right (bigM : Int) : bigMSlack bigM 0 1 = bigM := by
  dsimp [bigMSlack]
  exact Int.mul_one bigM

theorem bigMSlack_symm (bigM zi zj : Int) :
    bigMSlack bigM zi zj = bigMSlack bigM zj zi := by
  dsimp [bigMSlack]
  rw [Int.sub_eq_add_neg (a := 2) (b := zi), Int.sub_eq_add_neg (a := 2 + -zi) (b := zj)]
  rw [Int.sub_eq_add_neg (a := 2) (b := zj), Int.sub_eq_add_neg (a := 2 + -zj) (b := zi)]
  rw [Int.add_assoc 2 (-zi) (-zj), Int.add_comm (-zi) (-zj), ← Int.add_assoc 2 (-zj) (-zi)]

theorem bigMSlack_nonneg {bigM zi zj : Int} (hm : 0 <= bigM) (hi : zi <= 1) (hj : zj <= 1) :
    0 <= bigMSlack bigM zi zj := by
  dsimp [bigMSlack]
  have hs : zi + zj <= 2 := by
    have hsum := Int.add_le_add hi hj
    have h2 : (1 : Int) + 1 = 2 := rfl
    rw [h2] at hsum
    exact hsum
  have hnn : 0 <= 2 - zi - zj := by
    rw [Int.sub_eq_add_neg (a := 2) (b := zi), Int.sub_eq_add_neg (a := 2 + -zi) (b := zj)]
    rw [Int.add_assoc 2 (-zi) (-zj), ← Int.neg_add (a := zi) (b := zj)]
    rw [← Int.sub_eq_add_neg (a := 2) (b := zi + zj)]
    exact Int.sub_nonneg.mpr hs
  exact Int.mul_nonneg hm hnn

theorem seriesSpan_nonneg {dStart dEnd : Int} (h : dStart <= dEnd) :
    0 <= seriesSpan dEnd dStart := Int.sub_nonneg.mpr h

theorem seriesSpan_shift_invariant (dEnd dStart shift : Int) :
    seriesSpan (dEnd + shift) (dStart + shift) = seriesSpan dEnd dStart := by
  dsimp [seriesSpan]
  rw [Int.sub_eq_add_neg (a := dEnd + shift) (b := dStart + shift), Int.neg_add (a := dStart) (b := shift)]
  rw [Int.add_assoc dEnd shift (-dStart + -shift), Int.add_comm (-dStart) (-shift)]
  rw [← Int.add_assoc shift (-shift) (-dStart), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := dEnd) (b := dStart)]

theorem seriesSpan_antisymm (d1 d2 : Int) :
    seriesSpan d1 d2 = -(seriesSpan d2 d1) := by
  dsimp [seriesSpan]
  rw [Int.neg_sub]

theorem precedence_tight_lower {dMin diff : Int} (h : dMin <= diff) :
    dMin - 0 <= diff := by
  rw [Int.sub_zero]
  exact h

theorem precedence_tight_upper {dMax diff : Int} (h : diff <= dMax) :
    diff <= dMax + 0 := by
  rw [Int.add_zero]
  exact h

theorem unscheduled_penalty_complement_pos {z : Int} (h : z <= 1) : 0 <= 1 - z :=
  Int.sub_nonneg.mpr h

theorem series_linking_symmetric (z1 z2 : Int) (h : z1 = z2) : z1 - z2 = 0 := by
  rw [h, Int.sub_self]

theorem nurseExcess2_monotone_load {l1 l2 mu cap : Int} (h : l1 <= l2) :
    nurseExcess2 l1 mu cap <= nurseExcess2 l2 mu cap := by
  dsimp [nurseExcess2]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)) (mu * cap)

theorem nurseExcess2_monotone_cap {load mu c1 c2 : Int} (hm : 0 <= mu) (h : c1 <= c2) :
    nurseExcess2 load mu c2 <= nurseExcess2 load mu c1 := by
  dsimp [nurseExcess2]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h hm) (2 * load)

theorem chair_slot_total_pos {nB nD nT : Nat} (hb : 1 <= nB) (hd : 1 <= nD) (ht : 1 <= nT) :
    1 <= nB * nD * nT :=
  Nat.mul_le_mul (Nat.mul_le_mul hb hd) ht

theorem batch_day_horizon_monotone {d1 d2 : Nat} (h : d1 <= d2) : d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem objective_terms_nonneg {t1 t2 : Int} (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 := Int.add_nonneg h1 h2

theorem duration_pos_slot_advance (s : Nat) : s < s + 1 := Nat.lt_succ_self s

theorem intraday_block_sum_assoc (l1 l2 l3 : Int) : l1 + l2 + l3 = l1 + (l2 + l3) :=
  Int.add_assoc l1 l2 l3

end OutpatientChemoMilpScheduling
