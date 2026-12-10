-- DarbouxCofactorPlanar.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09890

namespace DarbouxCofactorPlanar

def darbouxDeriv (n px m py : Int) : Int := n * px + m * py

def darbouxProductRule (p1 d2 p2 d1 : Int) : Int := p1 * d2 + p2 * d1

def hamFlowN (hy : Int) : Int := hy

def hamFlowM (hx : Int) : Int := -hx

def psFactorSum (n1 q1 n2 q2 divD : Int) : Int := n1 * q1 + n2 * q2 + divD

theorem darbouxDeriv_ham_vanish (hx hy : Int) :
    darbouxDeriv (hamFlowN hy) hx (hamFlowM hx) hy = 0 := by
  dsimp [darbouxDeriv, hamFlowN, hamFlowM]
  rw [Int.neg_mul, Int.mul_comm hy hx, Int.add_right_neg]

theorem darbouxDeriv_zero_field (px py : Int) :
    darbouxDeriv 0 px 0 py = 0 := by
  dsimp [darbouxDeriv]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem darbouxDeriv_add_poly (n m px1 py1 px2 py2 : Int) :
    darbouxDeriv n (px1 + px2) m (py1 + py2) =
      darbouxDeriv n px1 m py1 + darbouxDeriv n px2 m py2 := by
  dsimp [darbouxDeriv]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem darbouxDeriv_scale_field (c n px m py : Int) :
    darbouxDeriv (c * n) px (c * m) py = c * darbouxDeriv n px m py := by
  dsimp [darbouxDeriv]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_add]

theorem darbouxDeriv_scale_poly (c n px m py : Int) :
    darbouxDeriv n (c * px) m (c * py) = c * darbouxDeriv n px m py := by
  dsimp [darbouxDeriv]
  have h1 : n * (c * px) = c * (n * px) := by ac_rfl
  have h2 : m * (c * py) = c * (m * py) := by ac_rfl
  rw [h1, h2, Int.mul_add]

theorem darboux_leibniz_cofactor_add (p1 p2 q1 q2 : Int) :
    darbouxProductRule p1 (q2 * p2) p2 (q1 * p1) = (q1 + q2) * (p1 * p2) := by
  dsimp [darbouxProductRule]
  have h1 : p1 * (q2 * p2) = q2 * (p1 * p2) := by ac_rfl
  have h2 : p2 * (q1 * p1) = q1 * (p1 * p2) := by ac_rfl
  rw [h1, h2, Int.add_mul, Int.add_comm]

theorem darboux_leibniz_first_integral (p1 p2 q : Int) :
    darbouxProductRule p1 ((-q) * p2) p2 (q * p1) = 0 := by
  rw [darboux_leibniz_cofactor_add, Int.add_right_neg, Int.zero_mul]

theorem darboux_leibniz_symm (p1 d2 p2 d1 : Int) :
    darbouxProductRule p2 d1 p1 d2 = darbouxProductRule p1 d2 p2 d1 := by
  dsimp [darbouxProductRule]
  rw [Int.add_comm]

theorem darboux_square_cofactor (p q : Int) :
    darbouxProductRule p (q * p) p (q * p) = (2 * q) * (p * p) := by
  rw [darboux_leibniz_cofactor_add]
  have c2 : (2 : Int) = 1 + 1 := rfl
  simp only [c2, Int.add_mul, Int.one_mul]

theorem psFactorSum_cancel (n1 q1 n2 q2 : Int) :
    psFactorSum n1 q1 n2 q2 (-(n1 * q1 + n2 * q2)) = 0 := by
  dsimp [psFactorSum]
  rw [Int.add_right_neg]

theorem psFactorSum_symm (n1 q1 n2 q2 divD : Int) :
    psFactorSum n2 q2 n1 q1 divD = psFactorSum n1 q1 n2 q2 divD := by
  dsimp [psFactorSum]
  rw [Int.add_comm (n2 * q2) (n1 * q1)]

theorem psFactorSum_scale (k n1 q1 n2 q2 divD : Int) :
    psFactorSum n1 (k * q1) n2 (k * q2) (k * divD) = k * psFactorSum n1 q1 n2 q2 divD := by
  dsimp [psFactorSum]
  have h1 : n1 * (k * q1) = k * (n1 * q1) := by ac_rfl
  have h2 : n2 * (k * q2) = k * (n2 * q2) := by ac_rfl
  rw [h1, h2, Int.mul_add, Int.mul_add]

theorem psFactorSum_ham_zero (n q : Int) :
    psFactorSum n q (-n) q 0 = 0 := by
  dsimp [psFactorSum]
  rw [Int.neg_mul, Int.add_right_neg, Int.add_zero]

theorem tropical_weight_monotone (w1 w2 i1 i2 j1 j2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hi : i1 <= i2) (hj : j1 <= j2) :
    w1 * i1 + w2 * j1 <= w1 * i2 + w2 * j2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left hi hw1) (Int.mul_le_mul_of_nonneg_left hj hw2)

theorem newton_shift_rho_step (w1 w2 i j : Int) :
    w1 * (i - 1) + w2 * j = (w1 * i + w2 * j) - w1 := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem newton_shift_m_step (w1 w2 i j : Int) :
    w1 * i + w2 * (j - 1) = (w1 * i + w2 * j) - w2 := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem newton_degree_shift_nonneg (nu w : Int) (h : w <= nu) :
    0 <= nu - w :=
  Int.sub_nonneg.mpr h

theorem lv_ham_saddle_deg : (1 : Int) + 1 = 2 := rfl

theorem lv_circle_cofactor_eval : (2 : Int) * (1 - 2 * 1) = -2 := rfl

theorem cofactor_deg_bound (d : Int) (hd : 1 <= d) :
    0 <= d - 1 :=
  Int.sub_nonneg.mpr hd

end DarbouxCofactorPlanar
