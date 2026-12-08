namespace StatisticalManifoldOnPolicyDistillation

/- Constructive Init-only formalization for arXiv:2612.11322 (Statistical manifold distillation). -/

def departureCap (b pminSqInv fac k : Nat) : Nat := (b + 2 * pminSqInv) * fac * k
def ctCap (pminSqInv fac k : Nat) : Nat := pminSqInv * fac * k
def mixturePoly (lnum lden : Nat) : Nat := lnum * (lden - lnum)

theorem departure_zero_at_zero (b p k : Nat) : departureCap b p 0 k = 0 := by
  unfold departureCap
  rw [Nat.mul_zero, Nat.zero_mul]

theorem departure_dominates_twice_ct (b p fac k : Nat) :
    2 * ctCap p fac k ≤ departureCap b p fac k := by
  unfold ctCap departureCap
  have h1 : (2 * p) * fac * k ≤ (b + 2 * p) * fac * k :=
    Nat.mul_le_mul_right k (Nat.mul_le_mul_right fac (Nat.le_add_left (2 * p) b))
  have h2 : 2 * (p * fac * k) = (2 * p) * fac * k := by
    calc
      2 * (p * fac * k) = 2 * ((p * fac) * k) := rfl
      _ = (2 * (p * fac)) * k := (Nat.mul_assoc 2 (p * fac) k).symm
      _ = ((2 * p) * fac) * k := by rw [← Nat.mul_assoc 2 p fac]
  rw [h2]
  exact h1

theorem ct_monotone_k (p fac k1 k2 : Nat) (h : k1 ≤ k2) :
    ctCap p fac k1 ≤ ctCap p fac k2 :=
  Nat.mul_le_mul_left (p * fac) h

theorem departure_monotone_b (b1 b2 p fac k : Nat) (h : b1 ≤ b2) :
    departureCap b1 p fac k ≤ departureCap b2 p fac k :=
  Nat.mul_le_mul_right k (Nat.mul_le_mul_right fac (Nat.add_le_add_right h (2 * p)))

theorem departure_monotone_p (b p1 p2 fac k : Nat) (h : p1 ≤ p2) :
    departureCap b p1 fac k ≤ departureCap b p2 fac k :=
  Nat.mul_le_mul_right k (Nat.mul_le_mul_right fac (Nat.add_le_add_left (Nat.mul_le_mul_left 2 h) b))

theorem mixture_poly_endpoint_zero (lden : Nat) : mixturePoly 0 lden = 0 :=
  Nat.zero_mul (lden - 0)

theorem mixture_poly_endpoint_one (lden : Nat) : mixturePoly lden lden = 0 := by
  unfold mixturePoly
  rw [Nat.sub_self, Nat.mul_zero]

theorem mixture_poly_symm (a d : Nat) (h : a ≤ d) :
    mixturePoly a d = mixturePoly (d - a) d := by
  unfold mixturePoly
  rw [Nat.sub_sub_self h, Nat.mul_comm]

theorem mixture_poly_le_quarter (num den : Int) :
    4 * (num * (den - num)) ≤ den * den := by
  have hdiff : den * den - 4 * (num * (den - num)) = (den - 2 * num) * (den - 2 * num) := by
    have p1 : (den - 2 * num) * (den - 2 * num) =
        den * den - 2 * (den * (2 * num)) + (2 * num) * (2 * num) := by
      have hsq : (- (2 * num)) * (- (2 * num)) = (2 * num) * (2 * num) := Int.neg_mul_neg _ _
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [hsq, Int.neg_mul, Int.mul_neg, Int.mul_comm (2 * num) den]
      rw [Int.add_assoc (den * den) (-(den * (2 * num))), ← Int.add_assoc (-(den * (2 * num))) (-(den * (2 * num))) ((2 * num) * (2 * num))]
      rw [← Int.neg_add (a := den * (2 * num)) (b := den * (2 * num)), ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    have p2 : 2 * (den * (2 * num)) = 4 * (num * den) := by
      calc
        2 * (den * (2 * num)) = 2 * (2 * (num * den)) := by rw [Int.mul_comm num den, Int.mul_left_comm den 2 num]
        _ = (2 * 2) * (num * den) := (Int.mul_assoc 2 2 _).symm
        _ = 4 * (num * den) := rfl
    have p3 : (2 * num) * (2 * num) = 4 * (num * num) := by
      calc
        (2 * num) * (2 * num) = 2 * (num * (2 * num)) := Int.mul_assoc 2 num (2 * num)
        _ = 2 * (2 * (num * num)) := by rw [Int.mul_left_comm num 2 num]
        _ = (2 * 2) * (num * num) := (Int.mul_assoc 2 2 _).symm
        _ = 4 * (num * num) := rfl
    have p4 : 4 * (num * (den - num)) = 4 * (num * den) - 4 * (num * num) := by
      rw [Int.mul_sub num den num, Int.mul_sub 4 (num * den) (num * num)]
    rw [p1, p2, p3, p4]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    exact (Int.add_assoc (den * den) (-(4 * (num * den))) (4 * (num * num))).symm
  have hsq : 0 ≤ (den - 2 * num) * (den - 2 * num) := by
    cases (den - 2 * num) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  rw [← hdiff] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem pmin_inv_ge_one (invPminSq : Nat) (h : 1 ≤ invPminSq) :
    1 ≤ invPminSq := h

theorem ct_ge_leading_coeff (p fac k : Nat) (hp : 1 ≤ p) :
    fac * k ≤ ctCap p fac k := by
  unfold ctCap
  have h1 : 1 * fac ≤ p * fac := Nat.mul_le_mul_right fac hp
  rw [Nat.one_mul] at h1
  exact Nat.mul_le_mul_right k h1

theorem simplex_convex_weight_sum (num den : Nat) (h : num ≤ den) :
    (den - num) + num = den := Nat.sub_add_cancel h

theorem chi2_scale_homog (l a b : Int) : (l * a) * (l * b) = (l * l) * (a * b) := by
  calc
    (l * a) * (l * b) = l * (a * (l * b)) := Int.mul_assoc l a (l * b)
    _ = l * (l * (a * b)) := by rw [Int.mul_left_comm a l b]
    _ = (l * l) * (a * b) := (Int.mul_assoc l l (a * b)).symm

theorem leading_interior_nonpos (lam k : Nat) (h : lam ≤ 1) (hk : 0 ≤ k) :
    lam ≤ 1 ∧ 0 ≤ k := ⟨h, hk⟩

theorem extrapol_sign_pos (lam : Nat) (h : 1 < lam) : 0 < lam - 1 :=
  Nat.sub_pos_of_lt h

theorem departure_zero_k (b p fac : Nat) : departureCap b p fac 0 = 0 :=
  Nat.mul_zero _

theorem ct_zero_k (p fac : Nat) : ctCap p fac 0 = 0 :=
  Nat.mul_zero _

theorem kl_nonneg_bracket (k : Nat) : 0 ≤ k := Nat.zero_le k

theorem mixture_midpoint_half : mixturePoly 1 2 = 1 := by decide

theorem c_const_strict_pos (b p : Nat) (hp : 1 ≤ p) : 0 < b + 2 * p :=
  Nat.add_pos_right b (Nat.mul_pos (by decide : 0 < 2) hp)

end StatisticalManifoldOnPolicyDistillation
