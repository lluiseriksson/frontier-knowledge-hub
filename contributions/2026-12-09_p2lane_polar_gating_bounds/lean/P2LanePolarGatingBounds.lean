/-
  arXiv:2612.10750 — P2Lane Perspective Polar Geometry & Feature Gating Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace P2LanePolarGatingBounds

def gateWeight (s gamma g : Int) : Int := (s - gamma) * s + gamma * g
def polarSq (x y : Int) : Int := x * x + y * y
def featBlend (s fPsi gamma g : Int) : Int := (s * s) * fPsi + gateWeight s gamma g

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem gate_weight_ge_base {s gamma g : Int} (hg0 : 0 <= gamma) (hgg : 0 <= g) :
    (s - gamma) * s <= gateWeight s gamma g := by
  unfold gateWeight
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hg0 hgg)

theorem gate_weight_le_top {s gamma g : Int} (hg0 : 0 <= gamma) (hgs : g <= s) :
    gateWeight s gamma g <= s * s := by
  unfold gateWeight
  have h1 : gamma * g <= gamma * s := Int.mul_le_mul_of_nonneg_left hgs hg0
  have hsum : (s - gamma) * s + gamma * g <= (s - gamma) * s + gamma * s :=
    Int.add_le_add_left h1 ((s - gamma) * s)
  have hid : (s - gamma) * s + gamma * s = s * s := by
    rw [← Int.add_mul, Int.sub_add_cancel]
  rw [← hid]
  exact hsum

theorem gate_weight_nonneg {s gamma g : Int}
    (hs : 0 <= s) (hgam0 : 0 <= gamma) (hgams : gamma <= s) (hg0 : 0 <= g) :
    0 <= gateWeight s gamma g :=
  Int.le_trans (Int.mul_nonneg (Int.sub_nonneg.mpr hgams) hs) (gate_weight_ge_base hgam0 hg0)

theorem gate_weight_at_zero_g (s gamma : Int) : gateWeight s gamma 0 = (s - gamma) * s := by
  unfold gateWeight
  rw [Int.mul_zero, Int.add_zero]

theorem gate_weight_at_full_g (s gamma : Int) : gateWeight s gamma s = s * s := by
  unfold gateWeight
  rw [← Int.add_mul, Int.sub_add_cancel]

theorem gate_weight_at_zero_gamma (s g : Int) : gateWeight s 0 g = s * s := by
  unfold gateWeight
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem gate_weight_at_full_gamma (s g : Int) : gateWeight s s g = s * g := by
  unfold gateWeight
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem gate_weight_monotone_g {s gamma g1 g2 : Int} (hg : 0 <= gamma) (hle : g1 <= g2) :
    gateWeight s gamma g1 <= gateWeight s gamma g2 := by
  unfold gateWeight
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hle hg) ((s - gamma) * s)

theorem gate_weight_monotone_gamma {s g1 g2 g : Int} (hgs : g <= s) (hle : g1 <= g2) :
    gateWeight s g2 g <= gateWeight s g1 g := by
  unfold gateWeight
  have hd : 0 <= (s - g1) * s + g1 * g - ((s - g2) * s + g2 * g) := by
    have hdiff : ((s - g1) * s + g1 * g) - ((s - g2) * s + g2 * g) = (g2 - g1) * (s - g) := by
      rw [Int.sub_mul, Int.sub_mul]
      have a1 : s * s - g1 * s + g1 * g = s * s - g1 * (s - g) := by
        have p1 : s * s - g1 * s = s * s + -(g1 * s) := Int.sub_eq_add_neg
        have p2 : s * s - (g1 * s - g1 * g) = s * s + -(g1 * s - g1 * g) := Int.sub_eq_add_neg
        have p3 : g1 * g - g1 * s = g1 * g + -(g1 * s) := Int.sub_eq_add_neg
        rw [Int.mul_sub g1 s g, p1, p2, Int.neg_sub, p3, Int.add_comm (g1 * g) (-(g1 * s))]
        exact Int.add_assoc (s * s) (-(g1 * s)) (g1 * g)
      have a2 : s * s - g2 * s + g2 * g = s * s - g2 * (s - g) := by
        have p1 : s * s - g2 * s = s * s + -(g2 * s) := Int.sub_eq_add_neg
        have p2 : s * s - (g2 * s - g2 * g) = s * s + -(g2 * s - g2 * g) := Int.sub_eq_add_neg
        have p3 : g2 * g - g2 * s = g2 * g + -(g2 * s) := Int.sub_eq_add_neg
        rw [Int.mul_sub g2 s g, p1, p2, Int.neg_sub, p3, Int.add_comm (g2 * g) (-(g2 * s))]
        exact Int.add_assoc (s * s) (-(g2 * s)) (g2 * g)
      rw [a1, a2]
      have q1 : s * s - g1 * (s - g) = s * s + -(g1 * (s - g)) := Int.sub_eq_add_neg
      have q2 : s * s - g2 * (s - g) = s * s + -(g2 * (s - g)) := Int.sub_eq_add_neg
      have q3 : (s * s + -(g1 * (s - g))) - (s * s + -(g2 * (s - g))) =
          (s * s + -(g1 * (s - g))) + -(s * s + -(g2 * (s - g))) := Int.sub_eq_add_neg
      rw [q1, q2, q3, Int.neg_add, Int.neg_neg]
      rw [Int.add_assoc (s * s) (-(g1 * (s - g))) (-(s * s) + g2 * (s - g))]
      rw [Int.add_comm (-(g1 * (s - g))) (-(s * s) + g2 * (s - g))]
      rw [Int.add_assoc (-(s * s)) (g2 * (s - g)) (-(g1 * (s - g)))]
      rw [← Int.add_assoc (s * s) (-(s * s)) (g2 * (s - g) + -(g1 * (s - g)))]
      rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg, ← Int.sub_mul]
    rw [hdiff]
    exact Int.mul_nonneg (Int.sub_nonneg.mpr hle) (Int.sub_nonneg.mpr hgs)
  exact Int.sub_nonneg.mp hd

theorem gate_weight_diff_g (s gamma g1 g2 : Int) :
    gateWeight s gamma g2 - gateWeight s gamma g1 = gamma * (g2 - g1) := by
  unfold gateWeight
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-((s - gamma) * s)) (-(gamma * g1))]
  rw [Int.add_assoc ((s - gamma) * s) (gamma * g2) (-(gamma * g1) + -((s - gamma) * s))]
  rw [Int.add_comm ((s - gamma) * s) (gamma * g2 + (-(gamma * g1) + -((s - gamma) * s)))]
  rw [← Int.add_assoc (gamma * g2) (-(gamma * g1)) (-((s - gamma) * s))]
  rw [Int.add_assoc (gamma * g2 + -(gamma * g1)) (-((s - gamma) * s)) ((s - gamma) * s)]
  rw [Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg, ← Int.mul_sub]

theorem polar_sq_nonneg (x y : Int) : 0 <= polarSq x y :=
  Int.add_nonneg (sq_nonneg_int x) (sq_nonneg_int y)

theorem polar_sq_comm (x y : Int) : polarSq x y = polarSq y x :=
  Int.add_comm (x * x) (y * y)

theorem polar_sq_neg_left (x y : Int) : polarSq (-x) y = polarSq x y := by
  unfold polarSq
  rw [Int.neg_mul_neg]

theorem polar_sq_neg_right (x y : Int) : polarSq x (-y) = polarSq x y := by
  unfold polarSq
  rw [Int.neg_mul_neg]

theorem polar_sq_neg_both (x y : Int) : polarSq (-x) (-y) = polarSq x y := by
  rw [polar_sq_neg_left, polar_sq_neg_right]

theorem polar_sq_zero_left (y : Int) : polarSq 0 y = y * y := by
  unfold polarSq
  rw [Int.zero_mul, Int.zero_add]

theorem polar_sq_zero_right (x : Int) : polarSq x 0 = x * x := by
  unfold polarSq
  rw [Int.mul_zero, Int.add_zero]

theorem polar_sq_ge_left (x y : Int) : x * x <= polarSq x y :=
  Int.le_add_of_nonneg_right (sq_nonneg_int y)

theorem polar_sq_ge_right (x y : Int) : y * y <= polarSq x y :=
  Int.le_add_of_nonneg_left (sq_nonneg_int x)

theorem polar_sq_scale (k x y : Int) : polarSq (k * x) (k * y) = (k * k) * polarSq x y := by
  unfold polarSq
  have hs : ∀ a : Int, (k * a) * (k * a) = (k * k) * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, ← Int.mul_assoc k k (a * a)]
  rw [hs x, hs y, Int.mul_add]

end P2LanePolarGatingBounds
