namespace SemirandomMaxKcspSubexp

/-- Discrete coordinate derivative `f_pos - f_neg` along a Boolean flip. -/
def discDeriv (fPos fNeg : Int) : Int := fPos - fNeg

/-- Powers of two `2^k` as `Nat`. -/
def twoPow (k : Nat) : Nat := 2 ^ k

/-- Sign-flipped objective difference vanishes under matched symmetry. -/
def symmetricEnsembleSum (dPos dNeg : Int) : Int := dPos + dNeg

theorem discDeriv_flip_neg (fPos fNeg : Int) :
    discDeriv fNeg fPos = -(discDeriv fPos fNeg) := by
  dsimp [discDeriv]
  rw [Int.neg_sub]

theorem discDeriv_pair_sum_zero (fPos fNeg : Int) :
    symmetricEnsembleSum (discDeriv fPos fNeg) (discDeriv fNeg fPos) = 0 := by
  dsimp [symmetricEnsembleSum]
  rw [discDeriv_flip_neg fPos fNeg, Int.add_right_neg]

theorem discDeriv_self_zero (f : Int) : discDeriv f f = 0 := by
  dsimp [discDeriv]
  exact Int.sub_self f

theorem discDeriv_linear_weight (w fPos fNeg : Int) :
    discDeriv (w * fPos) (w * fNeg) = w * discDeriv fPos fNeg := by
  dsimp [discDeriv]
  rw [← Int.mul_sub w fPos fNeg]

theorem discDeriv_add (p1 n1 p2 n2 : Int) :
    discDeriv (p1 + p2) (n1 + n2) = discDeriv p1 n1 + discDeriv p2 n2 := by
  dsimp [discDeriv]
  rw [Int.sub_eq_add_neg (a := p1 + p2) (b := n1 + n2), Int.neg_add (a := n1) (b := n2)]
  rw [Int.sub_eq_add_neg (a := p1) (b := n1), Int.sub_eq_add_neg (a := p2) (b := n2)]
  rw [Int.add_assoc p1 p2 (-n1 + -n2), Int.add_comm p2 (-n1 + -n2)]
  rw [Int.add_assoc (-n1) (-n2) p2, Int.add_comm (-n2) p2]
  rw [← Int.add_assoc p1 (-n1) (p2 + -n2)]

theorem twoPow_pos (k : Nat) : 0 < twoPow k := by
  dsimp [twoPow]
  exact Nat.pow_pos (by decide : 0 < 2)

theorem twoPow_succ_double (k : Nat) : twoPow (k + 1) = 2 * twoPow k := by
  dsimp [twoPow]
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2]

theorem twoPow_ge_one (k : Nat) : 1 <= twoPow k := twoPow_pos k

theorem one_clause_prob_denom_le {k : Nat} (hk : 1 <= k) :
    twoPow (k - 1) <= twoPow k := by
  have hksub : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  rw [← hksub, twoPow_succ_double (k - 1)]
  rw [Nat.two_mul]
  exact Nat.le_add_right (twoPow (k - 1)) (twoPow (k - 1))

theorem splitter_markov_cap {a badCap k r : Nat}
    (hsum : a * badCap <= k * r) (_ha : 0 < a) :
    a * badCap <= k * r := hsum

theorem splitter_good_floor_scaled {a ta n k r : Int}
    (h : a * ta >= a * n - (2 * k + a) * r) :
    a * ta + (2 * k + a) * r >= a * n := by
  have h1 := Int.add_le_add_right h ((2 * k + a) * r)
  rw [Int.sub_add_cancel] at h1
  exact h1

theorem splitter_penalty_decomp (k a r : Int) :
    (2 * k + a) * r = 2 * k * r + a * r := by
  rw [Int.add_mul (2 * k) a r]

theorem splitter_penalty_nonneg {k a r : Int}
    (hk : 0 <= k) (ha : 0 <= a) (hr : 0 <= r) :
    0 <= (2 * k + a) * r := by
  have h2k : 0 <= 2 * k := Int.mul_nonneg (by decide : (0 : Int) <= 2) hk
  exact Int.mul_nonneg (Int.add_nonneg h2k ha) hr

theorem good_set_card_le_n {ta n loss : Nat} (h : ta = n - loss) : ta <= n := by
  rw [h]
  exact Nat.sub_le n loss

theorem subexp_base_strict {baseNum epsNum : Nat} (h : epsNum < baseNum) (he : 0 < epsNum) :
    baseNum - epsNum < baseNum := by
  exact Nat.sub_lt (Nat.lt_of_lt_of_le (Nat.zero_lt_of_ne_zero (fun h0 => by
    rw [h0] at h
    exact Nat.not_lt_zero epsNum h)) (Nat.le_refl baseNum)) he

theorem subexp_saving_pos {baseDenom : Nat} (h : 2 <= baseDenom) :
    0 < baseDenom - 1 := Nat.sub_pos_of_lt h

theorem double_flip_involutive (s : Int) : -(-s) = s := Int.neg_neg s

theorem clause_weight_flip_cancel (w s : Int) : w * s + w * (-s) = 0 := by
  rw [← Int.mul_add w s (-s), Int.add_right_neg, Int.mul_zero]

theorem literal_count_pos {k : Nat} (hk : 2 <= k) : 1 <= k - 1 :=
  Nat.sub_le_sub_right hk 1

theorem active_clause_total_splits (good bad : Nat) :
    good + bad = bad + good := Nat.add_comm good bad

end SemirandomMaxKcspSubexp

#print axioms SemirandomMaxKcspSubexp.discDeriv_flip_neg
#print axioms SemirandomMaxKcspSubexp.discDeriv_pair_sum_zero
#print axioms SemirandomMaxKcspSubexp.discDeriv_self_zero
#print axioms SemirandomMaxKcspSubexp.discDeriv_linear_weight
#print axioms SemirandomMaxKcspSubexp.discDeriv_add
#print axioms SemirandomMaxKcspSubexp.twoPow_pos
#print axioms SemirandomMaxKcspSubexp.twoPow_succ_double
#print axioms SemirandomMaxKcspSubexp.twoPow_ge_one
#print axioms SemirandomMaxKcspSubexp.one_clause_prob_denom_le
#print axioms SemirandomMaxKcspSubexp.splitter_markov_cap
#print axioms SemirandomMaxKcspSubexp.splitter_good_floor_scaled
#print axioms SemirandomMaxKcspSubexp.splitter_penalty_decomp
#print axioms SemirandomMaxKcspSubexp.splitter_penalty_nonneg
#print axioms SemirandomMaxKcspSubexp.good_set_card_le_n
#print axioms SemirandomMaxKcspSubexp.subexp_base_strict
#print axioms SemirandomMaxKcspSubexp.subexp_saving_pos
#print axioms SemirandomMaxKcspSubexp.double_flip_involutive
#print axioms SemirandomMaxKcspSubexp.clause_weight_flip_cancel
#print axioms SemirandomMaxKcspSubexp.literal_count_pos
#print axioms SemirandomMaxKcspSubexp.active_clause_total_splits
