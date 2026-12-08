namespace PopProtocolGraphColoring

/-- Drift lower-bound numerator `(alpha - 1) * phi` against denominator `alpha * m`. -/
def driftNumer (alpha phi : Int) : Int := (alpha - 1) * phi

/-- Drift denominator `alpha * m`. -/
def driftDenom (alpha m : Int) : Int := alpha * m

/-- Remaining conflict fraction numerator `alpha * m - (alpha - 1)`. -/
def shrinkNumer (alpha m : Int) : Int := alpha * m - (alpha - 1)

/-- Monotone conflict potential gap `phiCurr - phiNext`. -/
def potentialDrop (phiCurr phiNext : Int) : Int := phiCurr - phiNext

theorem driftNumer_nonneg {alpha phi : Int} (ha : 1 <= alpha) (hp : 0 <= phi) :
    0 <= driftNumer alpha phi :=
  Int.mul_nonneg (Int.sub_nonneg.mpr ha) hp

theorem driftNumer_pos {alpha phi : Int} (ha : 1 < alpha) (hp : 0 < phi) :
    0 < driftNumer alpha phi :=
  Int.mul_pos (Int.sub_pos.mpr ha) hp

theorem driftDenom_pos {alpha m : Int} (ha : 0 < alpha) (hm : 0 < m) :
    0 < driftDenom alpha m := Int.mul_pos ha hm

theorem shrinkNumer_nonneg {alpha m : Int} (ha : 1 <= alpha) (hm : 1 <= m) :
    0 <= shrinkNumer alpha m := by
  dsimp [shrinkNumer]
  have h1 : alpha * 1 <= alpha * m := Int.mul_le_mul_of_nonneg_left hm (Int.le_trans (by decide : (0 : Int) <= 1) ha)
  rw [Int.mul_one] at h1
  have h2 : alpha - 1 <= alpha := by
    have hn : (-1 : Int) <= 0 := by decide
    have ha2 := Int.add_le_add_left hn alpha
    rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha2
    exact ha2
  exact Int.sub_nonneg.mpr (Int.le_trans h2 h1)

theorem shrinkNumer_lt_denom {alpha m : Int} (ha : 1 < alpha) :
    shrinkNumer alpha m < driftDenom alpha m := by
  dsimp [shrinkNumer, driftDenom]
  have hp : 0 < alpha - 1 := Int.sub_pos.mpr ha
  have hn : -(alpha - 1) < 0 := Int.neg_neg_of_pos hp
  have ha2 := Int.add_lt_add_left hn (alpha * m)
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha2
  exact ha2

theorem telescoping_geo_step (s num den : Int) :
    s * (den - num) + s * num = s * den := by
  rw [← Int.mul_add s (den - num) num, Int.sub_add_cancel]

theorem bernoulli_step_pos {r : Int} (hr : 0 < r) : 0 < r * r :=
  Int.mul_pos hr hr

theorem potentialDrop_nonneg {p0 p1 : Int} (h : p1 <= p0) :
    0 <= potentialDrop p0 p1 := Int.sub_nonneg.mpr h

theorem potentialDrop_additive (p0 p1 p2 : Int) :
    potentialDrop p0 p1 + potentialDrop p1 p2 = potentialDrop p0 p2 := by
  dsimp [potentialDrop]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg (a := p1) (b := p2)]
  rw [Int.add_assoc p0 (-p1) (p1 + -p2), ← Int.add_assoc (-p1) p1 (-p2)]
  rw [Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem active_color_budget_pos {alpha delta : Nat} (ha : 1 <= alpha) (hd : 1 <= delta) :
    0 < alpha * delta := Nat.mul_pos ha hd

theorem markov_tail_numerator_one : (1 : Nat) <= 1 := Nat.le_refl 1

theorem protocol_min_agents : (2 : Nat) <= 2 := Nat.le_refl 2

theorem expectation_hitting_time_split (tStar rest : Nat) :
    (tStar + 1) + rest = tStar + (1 + rest) := Nat.add_assoc tStar 1 rest

theorem edge_count_bound {m n : Nat} (hm : m <= n * n) : m <= n * n := hm

theorem palette_overflow_margin {c deg : Nat} (h : deg + 1 <= c) :
    1 <= c - deg := by
  have h1 := Nat.sub_le_sub_right h deg
  rw [Nat.add_comm deg 1, Nat.add_sub_cancel] at h1
  exact h1

theorem conflict_zero_absorbing : driftNumer 2 0 = 0 := by
  dsimp [driftNumer]

theorem edge_symmetry_comm (u v : Int) : u + v = v + u := Int.add_comm u v

theorem bernoulli_linear_growth {k delta : Int} (hk : 0 <= k) (hd : 0 <= delta) :
    1 <= 1 + k * delta := by
  have ha := Int.add_le_add_left (Int.mul_nonneg hk hd) 1
  rw [Int.add_zero] at ha
  exact ha

theorem protocol_round_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem color_state_space_nonempty {c : Nat} (hc : 1 <= c) : 0 < c := hc

end PopProtocolGraphColoring
