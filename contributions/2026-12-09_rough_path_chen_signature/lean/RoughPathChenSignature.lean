/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11088
  Li et al. — Rough Path Increment Additivity & Level-2 Chen Signature Identity
  (20 theorems, Init-only).
-/

namespace RoughPathChenSignature

def pathInc (a b : Int) : Int := b - a

def sig2 (a b : Int) : Int := pathInc a b * pathInc a b

def levyArea2 (x0 x1 x2 z0 z1 z2 : Int) : Int :=
  pathInc x0 x1 * pathInc z1 z2 - pathInc z0 z1 * pathInc x1 x2

theorem rough_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem pathInc_add (a b c : Int) : pathInc a b + pathInc b c = pathInc a c := by
  unfold pathInc
  rw [@Int.sub_eq_add_neg b a, @Int.sub_eq_add_neg c b, Int.add_comm b (-a)]
  rw [Int.add_assoc (-a) b (c + -b), Int.add_comm c (-b), <- Int.add_assoc b (-b) c]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-a) c, <- @Int.sub_eq_add_neg c a]

theorem pathInc_self (a : Int) : pathInc a a = 0 := by
  unfold pathInc
  exact Int.sub_self a

theorem pathInc_antisymm (a b : Int) : pathInc b a = -(pathInc a b) := by
  unfold pathInc
  rw [@Int.neg_sub b a]

theorem pathInc_roundtrip (a b : Int) : pathInc a b + pathInc b a = 0 := by
  rw [pathInc_add, pathInc_self]

theorem pathInc_shift (a b d : Int) : pathInc (a + d) (b + d) = pathInc a b := by
  unfold pathInc
  rw [@Int.sub_eq_add_neg (b + d) (a + d), @Int.neg_add a d]
  rw [Int.add_assoc b d (-a + -d), Int.add_comm (-a) (-d), <- Int.add_assoc d (-d) (-a)]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg b a]

theorem sig2_nonneg (a b : Int) : 0 <= sig2 a b :=
  rough_sq_nonneg (pathInc a b)

theorem sig2_self (a : Int) : sig2 a a = 0 := by
  unfold sig2
  rw [pathInc_self, Int.mul_zero]

theorem sig2_symm (a b : Int) : sig2 b a = sig2 a b := by
  unfold sig2
  rw [pathInc_antisymm, Int.neg_mul_neg]

theorem sig2_shift (a b d : Int) : sig2 (a + d) (b + d) = sig2 a b := by
  unfold sig2
  rw [pathInc_shift]

theorem chen_identity_1d (a b c : Int) :
    sig2 a c = sig2 a b + sig2 b c + 2 * (pathInc a b * pathInc b c) := by
  unfold sig2
  rw [<- pathInc_add a b c]
  rw [Int.add_mul (pathInc a b) (pathInc b c) (pathInc a b + pathInc b c)]
  rw [Int.mul_add (pathInc a b) (pathInc a b) (pathInc b c)]
  rw [Int.mul_add (pathInc b c) (pathInc a b) (pathInc b c), Int.mul_comm (pathInc b c) (pathInc a b)]
  rw [Int.add_assoc (pathInc a b * pathInc a b) (pathInc a b * pathInc b c) _]
  rw [<- Int.add_assoc (pathInc a b * pathInc b c) (pathInc a b * pathInc b c) (pathInc b c * pathInc b c)]
  rw [Int.add_comm (pathInc a b * pathInc b c + pathInc a b * pathInc b c) (pathInc b c * pathInc b c)]
  rw [<- Int.add_assoc (pathInc a b * pathInc a b) (pathInc b c * pathInc b c) _]
  rw [<- Int.two_mul (pathInc a b * pathInc b c)]

theorem chen_holder_bound (a b c : Int) : sig2 a c <= 2 * (sig2 a b + sig2 b c) := by
  rw [chen_identity_1d a b c]
  have hsq : 0 <= (pathInc a b - pathInc b c) * (pathInc a b - pathInc b c) :=
    rough_sq_nonneg (pathInc a b - pathInc b c)
  have hexp : (pathInc a b - pathInc b c) * (pathInc a b - pathInc b c) =
      (sig2 a b + sig2 b c) - 2 * (pathInc a b * pathInc b c) := by
    unfold sig2
    rw [Int.sub_mul (pathInc a b) (pathInc b c) (pathInc a b - pathInc b c)]
    rw [Int.mul_sub (pathInc a b) (pathInc a b) (pathInc b c), Int.mul_sub (pathInc b c) (pathInc a b) (pathInc b c)]
    rw [Int.mul_comm (pathInc b c) (pathInc a b)]
    rw [@Int.sub_eq_add_neg (pathInc a b * pathInc a b) _, @Int.sub_eq_add_neg (pathInc a b * pathInc b c) _]
    rw [@Int.sub_eq_add_neg (_ + _) _, @Int.neg_add (pathInc a b * pathInc b c) _, Int.neg_neg]
    rw [Int.add_assoc (pathInc a b * pathInc a b) _ _, <- Int.add_assoc (-(pathInc a b * pathInc b c)) _ _]
    rw [Int.add_comm (_ + _) (pathInc b c * pathInc b c), <- Int.add_assoc (pathInc a b * pathInc a b) _ _]
    rw [<- @Int.neg_add (pathInc a b * pathInc b c) (pathInc a b * pathInc b c), <- Int.two_mul _]
    rw [<- @Int.sub_eq_add_neg (pathInc a b * pathInc a b + pathInc b c * pathInc b c) _]
  rw [hexp] at hsq
  have hle := Int.le_of_sub_nonneg hsq
  have hadd := Int.add_le_add_left hle (sig2 a b + sig2 b c)
  rw [<- Int.two_mul (sig2 a b + sig2 b c)] at hadd
  exact hadd

theorem sig2_mid_zero (a c : Int) :
    sig2 a a + sig2 a c + 2 * (pathInc a a * pathInc a c) = sig2 a c := by
  exact (chen_identity_1d a a c).symm

theorem sig2_monotone_inc {a b c : Int} (h1 : a <= b) (h2 : b <= c) : sig2 a b <= sig2 a c := by
  unfold sig2
  have d1 : 0 <= pathInc a b := Int.sub_nonneg_of_le h1
  have d2 : 0 <= pathInc b c := Int.sub_nonneg_of_le h2
  have hle : pathInc a b <= pathInc a c := by
    rw [<- pathInc_add a b c]
    have t := Int.add_le_add_left d2 (pathInc a b)
    rw [Int.add_zero] at t
    exact t
  exact Int.mul_le_mul hle hle d1 (Int.le_trans d1 hle)

theorem levyArea2_collinear (x0 x1 x2 : Int) : levyArea2 x0 x1 x2 x0 x1 x2 = 0 := by
  unfold levyArea2
  exact Int.sub_self (pathInc x0 x1 * pathInc x1 x2)

theorem levyArea2_swap_xz (x0 x1 x2 z0 z1 z2 : Int) :
    levyArea2 z0 z1 z2 x0 x1 x2 = -(levyArea2 x0 x1 x2 z0 z1 z2) := by
  unfold levyArea2
  rw [@Int.neg_sub (pathInc x0 x1 * pathInc z1 z2) (pathInc z0 z1 * pathInc x1 x2)]

theorem levyArea2_const_x (x z0 z1 z2 : Int) : levyArea2 x x x z0 z1 z2 = 0 := by
  unfold levyArea2
  rw [pathInc_self, Int.zero_mul, Int.mul_zero, Int.sub_self]

theorem levyArea2_const_z (x0 x1 x2 z : Int) : levyArea2 x0 x1 x2 z z z = 0 := by
  unfold levyArea2
  rw [pathInc_self, Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem levyArea2_neg_z (x0 x1 x2 z0 z1 z2 : Int) :
    levyArea2 x0 x1 x2 (-z0) (-z1) (-z2) = -(levyArea2 x0 x1 x2 z0 z1 z2) := by
  unfold levyArea2 pathInc
  have hn : forall a b : Int, -b - -a = -(b - a) := by
    intro a b
    rw [@Int.sub_eq_add_neg (-b) (-a), Int.neg_neg, @Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg]
  rw [hn z1 z2, hn z0 z1, Int.mul_neg, Int.neg_mul, @Int.sub_eq_add_neg (-(_ * _)) (-(_ * _)), Int.neg_neg]
  rw [@Int.neg_sub ((x1 - x0) * (z2 - z1)) ((z1 - z0) * (x2 - x1)), @Int.sub_eq_add_neg ((z1 - z0) * (x2 - x1)) ((x1 - x0) * (z2 - z1))]
  rw [Int.add_comm ((z1 - z0) * (x2 - x1)) (-((x1 - x0) * (z2 - z1)))]

theorem levyArea2_zero_mid (x0 x2 z0 z2 : Int) : levyArea2 x0 x0 x2 z0 z0 z2 = 0 := by
  unfold levyArea2
  rw [pathInc_self x0, Int.zero_mul, pathInc_self z0, Int.zero_mul, Int.sub_self]

end RoughPathChenSignature
