/-
  arXiv:2612.10838 — Two-Way Functional ANOVA Sum-of-Squares & Correlated Kernel PSD Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FunctionalAnovaKernel

def anovaSum4 (mu a b ab : Int) : Int := mu + a + b + ab

def ssOrth4 (ssA ssB ssAB : Int) : Int := ssA + ssB + ssAB

def gram2 (v1 v2 rho : Int) : Int := v1 * v1 + v2 * v2 + 2 * rho * (v1 * v2)

def prodKern (kCont kCat : Int) : Int := kCont * kCat

theorem fanova_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem anovaSum4_zero_inter (mu a b : Int) : anovaSum4 mu a b 0 = mu + a + b := Int.add_zero (mu + a + b)

theorem anovaSum4_only_mu (mu : Int) : anovaSum4 mu 0 0 0 = mu := by
  unfold anovaSum4
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem anovaSum4_mono {m1 m2 a1 a2 b1 b2 g1 g2 : Int}
    (hm : m1 <= m2) (ha : a1 <= a2) (hb : b1 <= b2) (hg : g1 <= g2) :
    anovaSum4 m1 a1 b1 g1 <= anovaSum4 m2 a2 b2 g2 :=
  Int.add_le_add (Int.add_le_add (Int.add_le_add hm ha) hb) hg

theorem anovaSum4_scale (k mu a b ab : Int) :
    anovaSum4 (k * mu) (k * a) (k * b) (k * ab) = k * anovaSum4 mu a b ab := by
  unfold anovaSum4
  rw [<- Int.mul_add k mu a, <- Int.mul_add k (mu + a) b, <- Int.mul_add k (mu + a + b) ab]

theorem ssOrth4_nonneg {a b ab : Int} (ha : 0 <= a) (hb : 0 <= b) (hab : 0 <= ab) :
    0 <= ssOrth4 a b ab := Int.add_nonneg (Int.add_nonneg ha hb) hab

theorem ssOrth4_ge_mainA {a b ab : Int} (hb : 0 <= b) (hab : 0 <= ab) : a <= ssOrth4 a b ab := by
  unfold ssOrth4
  have h1 := Int.add_le_add_left (Int.add_nonneg hb hab) a
  rw [Int.add_zero] at h1
  rw [Int.add_assoc a b ab]
  exact h1

theorem ssOrth4_ge_inter {a b ab : Int} (ha : 0 <= a) (hb : 0 <= b) : ab <= ssOrth4 a b ab := by
  unfold ssOrth4
  have h := Int.add_le_add_right (Int.add_nonneg ha hb) ab
  rw [Int.zero_add] at h
  exact h

theorem ssOrth4_mono {a1 a2 b1 b2 c1 c2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) (hc : c1 <= c2) :
    ssOrth4 a1 b1 c1 <= ssOrth4 a2 b2 c2 := Int.add_le_add (Int.add_le_add ha hb) hc

theorem gram2_unit (v1 v2 : Int) : gram2 v1 v2 1 = (v1 + v2) * (v1 + v2) := by
  unfold gram2
  rw [Int.mul_one]
  rw [Int.add_mul v1 v2 (v1 + v2), Int.mul_add v1 v1 v2, Int.mul_add v2 v1 v2, Int.mul_comm v2 v1]
  rw [Int.add_assoc (v1 * v1) (v1 * v2) (v1 * v2 + v2 * v2), <- Int.add_assoc (v1 * v2) (v1 * v2) (v2 * v2)]
  rw [<- Int.two_mul (v1 * v2), Int.add_comm (2 * (v1 * v2)) (v2 * v2)]
  rw [<- Int.add_assoc (v1 * v1) (v2 * v2) (2 * (v1 * v2))]

theorem gram2_zero_corr (v1 v2 : Int) : gram2 v1 v2 0 = v1 * v1 + v2 * v2 := by
  unfold gram2
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem gram2_diag_nonneg (v1 v2 : Int) : 0 <= gram2 v1 v2 0 := by
  rw [gram2_zero_corr]
  exact Int.add_nonneg (fanova_sq_nonneg v1) (fanova_sq_nonneg v2)

theorem gram2_unit_nonneg (v1 v2 : Int) : 0 <= gram2 v1 v2 1 := by
  rw [gram2_unit]
  exact fanova_sq_nonneg (v1 + v2)

theorem gram2_symm (v1 v2 rho : Int) : gram2 v1 v2 rho = gram2 v2 v1 rho := by
  unfold gram2
  rw [Int.add_comm (v1 * v1) (v2 * v2), Int.mul_comm v1 v2]

theorem gram2_even (v1 v2 rho : Int) : gram2 (-v1) (-v2) rho = gram2 v1 v2 rho := by
  unfold gram2
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem gram2_scale (k v1 v2 rho : Int) :
    gram2 (k * v1) (k * v2) rho = k * k * gram2 v1 v2 rho := by
  unfold gram2
  have h1 : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  have h2 : 2 * rho * ((k * v1) * (k * v2)) = k * k * (2 * rho * (v1 * v2)) := by
    have hp : (k * v1) * (k * v2) = k * k * (v1 * v2) := by
      rw [Int.mul_assoc k v1 (k * v2), Int.mul_comm v1 (k * v2), Int.mul_assoc k v2 v1, Int.mul_comm v2 v1, <- Int.mul_assoc k k (v1 * v2)]
    rw [hp, <- Int.mul_assoc (2 * rho) (k * k) (v1 * v2), Int.mul_comm (2 * rho) (k * k), Int.mul_assoc (k * k) (2 * rho) (v1 * v2)]
  rw [h1 v1, h1 v2, h2, <- Int.mul_add (k * k) (v1 * v1) (v2 * v2)]
  rw [<- Int.mul_add (k * k) (v1 * v1 + v2 * v2) (2 * rho * (v1 * v2))]

theorem prodKern_le_cont {kCont kCat : Int} (h0 : 0 <= kCont) (hk : kCat <= 1) :
    prodKern kCont kCat <= kCont := by
  unfold prodKern
  have h := Int.mul_le_mul_of_nonneg_left hk h0
  rw [Int.mul_one] at h
  exact h

theorem prodKern_nonneg {kCont kCat : Int} (h1 : 0 <= kCont) (h2 : 0 <= kCat) :
    0 <= prodKern kCont kCat := Int.mul_nonneg h1 h2

theorem prodKern_zero_cat (kCont : Int) : prodKern kCont 0 = 0 := Int.mul_zero kCont

theorem prodKern_mono {a1 a2 b1 b2 : Int} (h0a : 0 <= a1) (h0b : 0 <= b1) (ha : a1 <= a2) (hb : b1 <= b2) :
    prodKern a1 b1 <= prodKern a2 b2 :=
  Int.mul_le_mul ha hb h0b (Int.le_trans h0a ha)

end FunctionalAnovaKernel
