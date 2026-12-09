namespace PosetOrthogonalArrayDegree

def poaCodeSize (lam qPow : Int) : Int := lam * qPow
def idealUnionSum (wUnion wInter : Int) : Int := wUnion + wInter
def posetWeightMargin (n w : Int) : Int := n - w
def regularDegree (n qTerm : Int) : Int := n * qTerm
def characterOrth (n q : Int) : Int := q * n

theorem thm01_poa_size_pos (lam qPow : Int) (hl : 0 < lam) (hq : 0 < qPow) :
    0 < poaCodeSize lam qPow := Int.mul_pos hl hq

theorem thm02_poa_size_ge_qpow (lam qPow : Int) (hl : 1 ≤ lam) (hq : 0 ≤ qPow) :
    qPow ≤ poaCodeSize lam qPow := by
  dsimp [poaCodeSize]
  have hm := Int.mul_le_mul_of_nonneg_right hl hq
  rw [Int.one_mul] at hm
  exact hm

theorem thm03_poa_monotone_in_index (l1 l2 qPow : Int) (hq : 0 ≤ qPow) (hl : l1 ≤ l2) :
    poaCodeSize l1 qPow ≤ poaCodeSize l2 qPow :=
  Int.mul_le_mul_of_nonneg_right hl hq

theorem thm04_poa_monotone_in_qpow (lam qp1 qp2 : Int) (hl : 0 ≤ lam) (hq : qp1 ≤ qp2) :
    poaCodeSize lam qp1 ≤ poaCodeSize lam qp2 :=
  Int.mul_le_mul_of_nonneg_left hq hl

theorem thm05_weight_bounded_slack (n w : Int) (h : w ≤ n) :
    0 ≤ posetWeightMargin n w := by
  dsimp [posetWeightMargin]
  exact Int.sub_nonneg.mpr h

theorem thm06_empty_weight_zero (n : Int) : posetWeightMargin n 0 = n := by
  dsimp [posetWeightMargin]
  exact Int.sub_zero n

theorem thm07_full_weight_zero_margin (n : Int) : posetWeightMargin n n = 0 := by
  dsimp [posetWeightMargin]
  exact Int.sub_self n

theorem thm08_ideal_weight_monotone_sum (ws wt wUnion wInter : Int)
    (h1 : wUnion ≤ ws + wt) (h2 : wInter = 0) :
    idealUnionSum wUnion wInter ≤ ws + wt := by
  dsimp [idealUnionSum]
  rw [h2, Int.add_zero]
  exact h1

theorem thm09_ideal_modular_equality (a b c : Int) :
    (a + b + c) + b = (a + b) + (b + c) := by
  rw [Int.add_assoc a b c, Int.add_assoc a (b + c) b, Int.add_comm (b + c) b,
      ← Int.add_assoc b b c, Int.add_assoc a b (b + c), Int.add_assoc b b c]

theorem thm10_modular_diff_zero (a b : Int) :
    (a + b) - (b + a) = 0 := by
  rw [Int.add_comm b a, Int.sub_self]

theorem thm11_graph_regular_degree_nonneg (n qTerm : Int) (hn : 0 ≤ n) (hq : 0 ≤ qTerm) :
    0 ≤ regularDegree n qTerm := Int.mul_nonneg hn hq

theorem thm12_graph_regular_degree_pos (n qTerm : Int) (hn : 0 < n) (hq : 0 < qTerm) :
    0 < regularDegree n qTerm := Int.mul_pos hn hq

theorem thm13_strength_zero_trivial_code (c : Int) : poaCodeSize c 1 = c := by
  dsimp [poaCodeSize]
  exact Int.mul_one c

theorem thm14_strength_step_scale (lam qPow q : Int) :
    poaCodeSize lam (qPow * q) = poaCodeSize lam qPow * q := by
  dsimp [poaCodeSize]
  rw [Int.mul_assoc]

theorem thm15_char_orth_zero_cancel (x q : Int) (h : x + (-x) = 0) :
    q * (x + (-x)) = 0 := by
  rw [h, Int.mul_zero]

theorem thm16_char_orth_nonneg (n q : Int) (hn : 0 ≤ n) (hq : 0 ≤ q) :
    0 ≤ characterOrth n q := Int.mul_nonneg hq hn

theorem thm17_submodular_slack_nonneg (ws wt wUnion wInter : Int)
    (h : idealUnionSum wUnion wInter ≤ ws + wt) :
    0 ≤ (ws + wt) - idealUnionSum wUnion wInter :=
  Int.sub_nonneg.mpr h

theorem thm18_antichain_two_power_lower (t : Int) (ht : 1 ≤ t) :
    0 < 2 * t := Int.mul_pos (by decide : (0 : Int) < 2) (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht)

theorem thm19_oa_432_uniform_fiber : poaCodeSize 1 4 = 4 := by decide

theorem thm20_weight_gap_antitone (n w1 w2 : Int) (hw : w1 ≤ w2) :
    posetWeightMargin n w2 ≤ posetWeightMargin n w1 := by
  dsimp [posetWeightMargin]
  exact Int.sub_le_sub_left hw n

end PosetOrthogonalArrayDegree
