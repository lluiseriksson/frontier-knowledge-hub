namespace EvenDistanceHammingBallBounds

def parityLiftEven (k : Int) : Int := 2 * k + 0
def parityLiftOdd (k : Int) : Int := (2 * k + 1) + 1
def twoCeilOdd (k : Int) : Int := 2 * (k + 1)
def ballStep (s cur : Int) : Int := s + cur
def critBoundary (t : Int) : Int := 2 * t + 2

theorem thm01_parity_lift_even (k : Int) :
    parityLiftEven k = 2 * k := by
  dsimp [parityLiftEven]
  rw [Int.add_zero]

theorem thm02_parity_lift_odd_matches_two_ceil (k : Int) :
    parityLiftOdd k = twoCeilOdd k := by
  dsimp [parityLiftOdd, twoCeilOdd]
  rw [Int.mul_add, Int.mul_one]
  have h1 : (1 : Int) + 1 = 2 := by decide
  rw [Int.add_assoc (2 * k) 1 1, h1]

theorem thm03_parity_lift_odd_strictly_exceeds (k : Int) :
    2 * k + 1 < parityLiftOdd k := by
  dsimp [parityLiftOdd]
  have ha := Int.add_lt_add_left (by decide : (0 : Int) < 1) (2 * k + 1)
  rw [Int.add_zero] at ha
  exact ha

theorem thm04_parity_lift_odd_slack_at_most_one (k : Int) :
    parityLiftOdd k - (2 * k + 1) = 1 := by
  dsimp [parityLiftOdd]
  have s1 : (2 * k + 1) + 1 - (2 * k + 1) = ((2 * k + 1) + 1) + -(2 * k + 1) := Int.sub_eq_add_neg
  rw [s1, Int.add_comm (2 * k + 1) 1, Int.add_assoc 1 (2 * k + 1) (-(2 * k + 1)),
      Int.add_right_neg, Int.add_zero]

theorem thm05_kleitman_odd_even_doubling (vPrev cPrev : Int) :
    2 * vPrev ≤ 2 * (vPrev + cPrev) ↔ 0 ≤ 2 * cPrev := by
  rw [Int.mul_add 2 vPrev cPrev]
  exact ⟨fun h => by
    have hs := Int.sub_le_sub_right h (2 * vPrev)
    rw [Int.sub_self, Int.add_comm (2 * vPrev) (2 * cPrev)] at hs
    have s1 : 2 * cPrev + 2 * vPrev - 2 * vPrev = 2 * cPrev + 2 * vPrev + -(2 * vPrev) := Int.sub_eq_add_neg
    rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero] at hs
    exact hs,
    fun h => by
      have ha0 := Int.add_le_add_left h (2 * vPrev)
      rw [Int.add_zero] at ha0
      exact ha0⟩

theorem thm06_ball_step_monotone (s cur : Int) (hc : 0 ≤ cur) :
    s ≤ ballStep s cur := by
  dsimp [ballStep]
  have ha := Int.add_le_add_left hc s
  rw [Int.add_zero] at ha
  exact ha

theorem thm07_ball_step_strict (s cur : Int) (hc : 0 < cur) :
    s < ballStep s cur := by
  dsimp [ballStep]
  have ha := Int.add_lt_add_left hc s
  rw [Int.add_zero] at ha
  exact ha

theorem thm08_crit_boundary_step (t : Int) :
    critBoundary (t + 1) = critBoundary t + 2 := by
  dsimp [critBoundary]
  rw [Int.mul_add, Int.mul_one, Int.add_assoc (2 * t) 2 2]

theorem thm09_crit_boundary_pos (t : Int) (ht : 0 ≤ t) :
    2 ≤ critBoundary t := by
  dsimp [critBoundary]
  have hm := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) ht
  have ha := Int.add_le_add_right hm 2
  rw [Int.zero_add] at ha
  exact ha

theorem thm10_crit_half_sum_rule (halfSum : Int) :
    2 * halfSum - halfSum = halfSum := by
  have ht : (2 : Int) = 1 + 1 := by decide
  rw [ht, Int.add_mul, Int.one_mul]
  have s1 : halfSum + halfSum - halfSum = halfSum + halfSum + -halfSum := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm11_subcrit_below_threshold (n t : Int) (h : n ≤ 2 * t + 1) :
    n < critBoundary t := by
  dsimp [critBoundary]
  exact Int.lt_of_le_of_lt h (Int.add_lt_add_left (by decide : (1 : Int) < 2) (2 * t))

theorem thm12_supercrit_at_least_threshold (n t : Int) (h : 2 * t + 2 ≤ n) :
    critBoundary t ≤ n := h

theorem thm13_pascal_identity_step (cLeft cRight : Int) (h : 0 ≤ cLeft) (h2 : 0 ≤ cRight) :
    cLeft ≤ cLeft + cRight ∧ cRight ≤ cLeft + cRight := by
  have ha1 := Int.add_le_add_left h2 cLeft
  have ha2 := Int.add_le_add_right h cRight
  rw [Int.add_zero] at ha1
  rw [Int.zero_add] at ha2
  exact And.intro ha1 ha2

theorem thm14_kleitman_odd_even_gap (a b : Int) (h : a ≤ b) :
    0 ≤ 2 * b - 2 * a := by
  rw [← Int.mul_sub]
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.sub_nonneg.mpr h)

theorem thm15_parity_lift_monotone (h1 h2 : Int) (hh : 2 * h1 ≤ 2 * h2) :
    parityLiftEven h1 ≤ parityLiftEven h2 := by
  dsimp [parityLiftEven]
  rw [Int.add_zero, Int.add_zero]
  exact hh

theorem thm16_parity_odd_lift_monotone (k1 k2 : Int) (hk : k1 ≤ k2) :
    parityLiftOdd k1 ≤ parityLiftOdd k2 := by
  dsimp [parityLiftOdd]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) ≤ 2)) 1) 1

theorem thm17_even_dist_preserves_even_sum (k1 k2 : Int) :
    parityLiftEven k1 + parityLiftEven k2 = 2 * (k1 + k2) := by
  dsimp [parityLiftEven]
  rw [Int.add_zero, Int.add_zero, ← Int.mul_add]

theorem thm18_two_odd_lifts_sum_even (k1 k2 : Int) :
    parityLiftOdd k1 + parityLiftOdd k2 = 2 * (k1 + k2 + 2) := by
  rw [thm02_parity_lift_odd_matches_two_ceil k1, thm02_parity_lift_odd_matches_two_ceil k2]
  dsimp [twoCeilOdd]
  have h11 : (1 : Int) + 1 = 2 := by decide
  rw [← Int.mul_add 2 (k1 + 1) (k2 + 1),
      Int.add_assoc k1 1 (k2 + 1), Int.add_comm 1 (k2 + 1),
      Int.add_assoc k2 1 1, h11, ← Int.add_assoc k1 k2 2]

theorem thm19_crit_n4_t1 : critBoundary 1 = 4 := by decide

theorem thm20_hamming_singleton_ball (n : Int) (hn : 0 < n) : 1 < 1 + n := by
  have ha := Int.add_lt_add_left hn 1
  rw [Int.add_zero] at ha
  exact ha

end EvenDistanceHammingBallBounds
