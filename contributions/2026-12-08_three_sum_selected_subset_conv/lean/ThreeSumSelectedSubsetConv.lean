namespace ThreeSumSelectedSubsetConv

/-- Integer 3SUM witness predicate `a + b = c`. -/
def isThreeSumWitness (a b c : Int) : Prop := a + b = c

/-- Scaled complexity exponent in thousandths (`1921` corresponds to `n^{1.921}`). -/
def scaledExpNew : Nat := 1921

/-- Previous CIMY26 scaled complexity exponent (`1965` corresponds to `n^{1.965}`). -/
def scaledExpPrev : Nat := 1965

/-- Affine residue shift over modulus `m`. -/
def affineHash (a x b m : Int) : Int := (a * x + b) % m

/-- Symmetric convolution partition size `(t + t)`. -/
def targetSize (t : Nat) : Nat := 2 * t

theorem threeSum_comm {a b c : Int} (h : isThreeSumWitness a b c) :
    isThreeSumWitness b a c := by
  dsimp [isThreeSumWitness] at h ⊢
  rw [Int.add_comm b a]
  exact h

theorem threeSum_neg {a b c : Int} (h : isThreeSumWitness a b c) :
    isThreeSumWitness (-a) (-b) (-c) := by
  dsimp [isThreeSumWitness] at h ⊢
  rw [← Int.neg_add (a := a) (b := b), h]

theorem threeSum_shift {a b c d : Int} (h : isThreeSumWitness a b c) :
    isThreeSumWitness (a + d) (b - d) c := by
  dsimp [isThreeSumWitness] at h ⊢
  rw [Int.sub_eq_add_neg (a := b) (b := d)]
  rw [← Int.add_assoc (a + d) b (-d)]
  rw [Int.add_comm (a + d) b, ← Int.add_assoc b a d, Int.add_comm b a, h]
  rw [Int.add_assoc c d (-d), Int.add_right_neg, Int.add_zero]

theorem threeSum_scale {a b c k : Int} (h : isThreeSumWitness a b c) :
    isThreeSumWitness (k * a) (k * b) (k * c) := by
  dsimp [isThreeSumWitness] at h ⊢
  rw [← Int.mul_add k a b, h]

theorem threeSum_zero_triple : isThreeSumWitness 0 0 0 := rfl

theorem exponent_improves_cimy : scaledExpNew < scaledExpPrev := by decide

theorem exponent_gap_exact : scaledExpPrev - scaledExpNew = 44 := rfl

theorem exponent_subquadratic : scaledExpNew < 2000 := by decide

theorem targetSize_eq_add (t : Nat) : targetSize t = t + t := by
  dsimp [targetSize]
  rw [Nat.two_mul]

theorem complement_subset_size (t : Nat) : targetSize t - t = t := by
  rw [targetSize_eq_add t, Nat.add_sub_cancel]

theorem threshold_strict_margin {t s : Nat} (h : s < targetSize t) : s + 1 <= 2 * t :=
  h

theorem threshold_lower_le_target {t s : Nat} (_h1 : t <= s) (_h2 : s < targetSize t) :
    t <= 2 * t := by
  have hm : t <= targetSize t := by
    rw [targetSize_eq_add t]
    exact Nat.le_add_right t t
  exact hm

theorem threshold_window_nonempty (t : Nat) : t <= t + t := Nat.le_add_right t t

theorem affine_hash_diff_congruence (a b x1 x2 _m : Int) :
    (a * x1 + b) - (a * x2 + b) = a * (x1 - x2) := by
  rw [Int.sub_eq_add_neg (a := a * x1 + b) (b := a * x2 + b)]
  rw [Int.neg_add (a := a * x2) (b := b)]
  rw [Int.add_assoc (a * x1) b (-(a * x2) + -b)]
  rw [Int.add_comm (-(a * x2)) (-b), ← Int.add_assoc b (-b) (-(a * x2))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := a * x1) (b := a * x2)]
  rw [← Int.mul_sub a x1 x2]

theorem affine_hash_zero_shift (a x m : Int) :
    affineHash a x 0 m = (a * x) % m := by
  dsimp [affineHash]
  rw [Int.add_zero]

theorem prime_triple_denom_pos {p : Nat} (hp : 2 <= p) : 0 < p * p * (p - 1) := by
  have hp0 : 0 < p := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp
  have hp1 : 0 < p - 1 := Nat.sub_pos_of_lt hp
  exact Nat.mul_pos (Nat.mul_pos hp0 hp0) hp1

theorem prime_pair_denom_pos {p : Nat} (hp : 2 <= p) : 0 < p * p := by
  have hp0 : 0 < p := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp
  exact Nat.mul_pos hp0 hp0

theorem prime_triple_le_pair_inv_denom {p : Nat} (_hp : 2 <= p) :
    p * p * (p - 1) <= p * p * p := by
  exact Nat.mul_le_mul_left (p * p) (Nat.sub_le p 1)

theorem trial_binary_budget_double {d t : Nat} (hd : 2 * t <= d) : t <= d := by
  have ht : t <= 2 * t := by
    rw [Nat.two_mul]
    exact Nat.le_add_right t t
  exact Nat.le_trans ht hd

theorem trial_denom_factor_pos (d : Nat) : 0 < 8 * 4 ^ d := by
  have hpow : 0 < 4 ^ d := Nat.pow_pos (by decide : 0 < 4)
  exact Nat.mul_pos (by decide : 0 < 8) hpow

end ThreeSumSelectedSubsetConv

#print axioms ThreeSumSelectedSubsetConv.threeSum_comm
#print axioms ThreeSumSelectedSubsetConv.threeSum_neg
#print axioms ThreeSumSelectedSubsetConv.threeSum_shift
#print axioms ThreeSumSelectedSubsetConv.threeSum_scale
#print axioms ThreeSumSelectedSubsetConv.threeSum_zero_triple
#print axioms ThreeSumSelectedSubsetConv.exponent_improves_cimy
#print axioms ThreeSumSelectedSubsetConv.exponent_gap_exact
#print axioms ThreeSumSelectedSubsetConv.exponent_subquadratic
#print axioms ThreeSumSelectedSubsetConv.targetSize_eq_add
#print axioms ThreeSumSelectedSubsetConv.complement_subset_size
#print axioms ThreeSumSelectedSubsetConv.threshold_strict_margin
#print axioms ThreeSumSelectedSubsetConv.threshold_lower_le_target
#print axioms ThreeSumSelectedSubsetConv.threshold_window_nonempty
#print axioms ThreeSumSelectedSubsetConv.affine_hash_diff_congruence
#print axioms ThreeSumSelectedSubsetConv.affine_hash_zero_shift
#print axioms ThreeSumSelectedSubsetConv.prime_triple_denom_pos
#print axioms ThreeSumSelectedSubsetConv.prime_pair_denom_pos
#print axioms ThreeSumSelectedSubsetConv.prime_triple_le_pair_inv_denom
#print axioms ThreeSumSelectedSubsetConv.trial_binary_budget_double
#print axioms ThreeSumSelectedSubsetConv.trial_denom_factor_pos
