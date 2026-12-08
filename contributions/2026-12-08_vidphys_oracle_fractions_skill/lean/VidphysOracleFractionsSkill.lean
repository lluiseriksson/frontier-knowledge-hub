/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11319
  Su et al. — VidPhysOracle Fractions Skill Score & IoU Conservation
  (20 theorems, Init-only).
-/

namespace VidphysOracleFractionsSkill

def fssErr (p g : Int) : Int := (p - g) * (p - g)

def fssEnergy (p g : Int) : Int := p * p + g * g

def fssNum (p g : Int) : Int := fssEnergy p g - fssErr p g

theorem vpo_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem fssErr_nonneg (p g : Int) : 0 <= fssErr p g := vpo_sq_nonneg (p - g)

theorem fssEnergy_nonneg (p g : Int) : 0 <= fssEnergy p g :=
  Int.add_nonneg (vpo_sq_nonneg p) (vpo_sq_nonneg g)

theorem fssErr_perfect (p : Int) : fssErr p p = 0 := by
  unfold fssErr
  rw [Int.sub_self, Int.mul_zero]

theorem fssErr_symm (p g : Int) : fssErr p g = fssErr g p := by
  unfold fssErr
  rw [<- Int.neg_sub g p, Int.neg_mul_neg]

theorem fssEnergy_symm (p g : Int) : fssEnergy p g = fssEnergy g p :=
  Int.add_comm (p * p) (g * g)

theorem fssNum_eq_two_mul (p g : Int) : fssNum p g = 2 * (p * g) := by
  unfold fssNum fssEnergy fssErr
  have hm : (p - g) * (p - g) = (p * p + g * g) + -(2 * (p * g)) := by
    rw [Int.sub_mul p g (p - g), Int.mul_sub p p g, Int.mul_sub g p g, Int.mul_comm g p]
    rw [@Int.sub_eq_add_neg (p * p - p * g) (p * g - g * g), @Int.neg_sub (p * g) (g * g)]
    rw [@Int.sub_eq_add_neg (p * p) (p * g), @Int.sub_eq_add_neg (g * g) (p * g)]
    rw [Int.add_assoc (p * p) (-(p * g)) (g * g + -(p * g))]
    rw [Int.add_comm (-(p * g)) (g * g + -(p * g)), Int.add_assoc (g * g) (-(p * g)) (-(p * g))]
    rw [<- Int.add_assoc (p * p) (g * g) (-(p * g) + -(p * g))]
    rw [<- @Int.neg_add (p * g) (p * g), <- Int.two_mul (p * g)]
  rw [hm, @Int.sub_eq_add_neg (p * p + g * g) ((p * p + g * g) + -(2 * (p * g)))]
  rw [@Int.neg_add (p * p + g * g) (-(2 * (p * g))), Int.neg_neg]
  rw [<- Int.add_assoc (p * p + g * g) (-(p * p + g * g)) (2 * (p * g))]
  rw [Int.add_right_neg, Int.zero_add]

theorem fssErr_le_energy {p g : Int} (hp : 0 <= p) (hg : 0 <= g) :
    fssErr p g <= fssEnergy p g := by
  have hnn : 0 <= fssNum p g := by
    rw [fssNum_eq_two_mul]
    exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg hp hg)
  exact Int.le_of_sub_nonneg hnn

theorem fssNum_nonneg {p g : Int} (hp : 0 <= p) (hg : 0 <= g) : 0 <= fssNum p g := by
  rw [fssNum_eq_two_mul]
  exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg hp hg)

theorem fssNum_le_energy (p g : Int) : fssNum p g <= fssEnergy p g := by
  unfold fssNum
  exact Int.sub_le_self (fssEnergy p g) (fssErr_nonneg p g)

theorem fssNum_symm (p g : Int) : fssNum p g = fssNum g p := by
  rw [fssNum_eq_two_mul, fssNum_eq_two_mul, Int.mul_comm p g]

theorem fssNum_zero_left (g : Int) : fssNum 0 g = 0 := by
  rw [fssNum_eq_two_mul, Int.zero_mul, Int.mul_zero]

theorem fssNum_zero_right (p : Int) : fssNum p 0 = 0 := by
  rw [fssNum_eq_two_mul, Int.mul_zero, Int.mul_zero]

theorem fssNum_perfect (p : Int) : fssNum p p = fssEnergy p p := by
  unfold fssNum
  rw [fssErr_perfect, Int.sub_zero]

theorem fssErr_even (p g : Int) : fssErr (-p) (-g) = fssErr p g := by
  unfold fssErr
  have h : -p - -g = -(p - g) := by
    rw [@Int.sub_eq_add_neg (-p) (-g), Int.neg_neg, @Int.neg_sub p g]
    rw [@Int.sub_eq_add_neg g p, Int.add_comm g (-p)]
  rw [h, Int.neg_mul_neg]

theorem fssEnergy_even (p g : Int) : fssEnergy (-p) (-g) = fssEnergy p g := by
  unfold fssEnergy
  rw [Int.neg_mul_neg p p, Int.neg_mul_neg g g]

theorem fssErr_mono_p {p1 p2 g : Int} (hg : g <= p1) (hp : p1 <= p2) :
    fssErr p1 g <= fssErr p2 g := by
  unfold fssErr
  have h1 : 0 <= p1 - g := Int.sub_nonneg_of_le hg
  have hle : p1 - g <= p2 - g := Int.sub_le_sub_right hp g
  exact Int.mul_le_mul hle hle h1 (Int.le_trans h1 hle)

theorem fssErr_sample : fssErr 3 5 = 4 := rfl

theorem fssEnergy_sample : fssEnergy 3 5 = 34 := rfl

theorem fssNum_sample : fssNum 3 5 = 30 := rfl

end VidphysOracleFractionsSkill
