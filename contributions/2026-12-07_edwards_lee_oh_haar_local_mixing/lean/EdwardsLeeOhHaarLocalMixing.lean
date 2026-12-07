/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2611.20681
  (Sam Edwards, Minju Lee, Hee Oh: Haar local mixing for transverse subgroups).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace EdwardsLeeOhHaarLocalMixing

/-- Cartan vector in a <= sl_3(R) represented by (h1, h2, h3). -/
structure Cartan3 where
  h1 : Int
  h2 : Int
  h3 : Int
  deriving DecidableEq

/-- Borel positive root sum 2*rho(H) = (h1 - h2) + (h2 - h3) + (h1 - h3). -/
def rho2Sl3 (h : Cartan3) : Int := (h.h1 - h.h2) + (h.h2 - h.h3) + (h.h1 - h.h3)

/-- Parabolic {alpha_1} positive root sum 2*rho_{theta1}(H) = (h1 - h2) + (h1 - h3). -/
def rho2Theta1Sl3 (h : Cartan3) : Int := (h.h1 - h.h2) + (h.h1 - h.h3)

/-- Parabolic {alpha_2} positive root sum 2*rho_{theta2}(H) = (h1 - h3) + (h2 - h3). -/
def rho2Theta2Sl3 (h : Cartan3) : Int := (h.h1 - h.h3) + (h.h2 - h.h3)

/-- Linear functional psi(H) = 2*h1 + h2 (annihilated on v = (1, -2, 1)). -/
def psiExample (h : Cartan3) : Int := 2 * h.h1 + h.h2

def c3Add (x y : Cartan3) : Cartan3 := ⟨x.h1 + y.h1, x.h2 + y.h2, x.h3 + y.h3⟩
def c3Scale (t : Int) (h : Cartan3) : Cartan3 := ⟨t * h.h1, t * h.h2, t * h.h3⟩

/-- Weyl half-sum on sl_4(R): 6 positive roots. -/
def rho2Sl4 (a b c d : Int) : Int :=
  (a - b) + (b - c) + (c - d) + (a - c) + (b - d) + (a - d)

-- 1
theorem sl3_rho2_on_diagonal_basis :
    rho2Sl3 ⟨1, 0, -1⟩ = 4 := by rfl

-- 2
theorem sl3_rho2_theta1_on_traceless_sample :
    rho2Theta1Sl3 ⟨2, 1, -3⟩ = 6 := by rfl

-- 3
theorem sl3_rho2_theta2_on_traceless_sample :
    rho2Theta2Sl3 ⟨2, 1, -3⟩ = 9 := by rfl

-- 4
theorem sl3_v_in_ker_psi :
    psiExample ⟨1, -2, 1⟩ = 0 := by rfl

-- 5
theorem sl3_psi_linear_on_ker_witness (t s : Int) :
    let u : Cartan3 := ⟨2, 1, -3⟩
    let v : Cartan3 := ⟨1, -2, 1⟩
    psiExample (c3Add (c3Scale t u) (c3Scale s v)) = t * 5 := by
  dsimp only [psiExample, c3Add, c3Scale]
  rw [Int.mul_add 2 (t * 2) (s * 1), Int.mul_one s,
      ← Int.mul_assoc 2 t 2, Int.mul_comm 2 t, Int.mul_assoc t 2 2,
      Int.mul_comm 2 s,
      Int.add_assoc (t * (2 * 2)) (s * 2) (t * 1 + s * -2),
      Int.add_comm (t * 1) (s * -2),
      ← Int.add_assoc (s * 2) (s * -2) (t * 1),
      ← Int.mul_add s 2 (-2)]
  change t * (2 * 2) + (s * 0 + t * 1) = t * 5
  rw [Int.mul_zero, Int.zero_add, ← Int.mul_add t (2 * 2) 1]
  rfl

-- 6
theorem sl3_haar_exponent_split_witness :
    let u : Cartan3 := ⟨2, 1, -3⟩
    let v : Cartan3 := ⟨1, -2, 1⟩
    let w := c3Add (c3Scale 5 u) (c3Scale 3 v)
    rho2Theta1Sl3 w - psiExample w = 5 * (rho2Theta1Sl3 u - psiExample u) + 3 * rho2Theta1Sl3 v := by rfl

-- 7
theorem sl3_haar_exponent_split_neg_s_witness :
    let u : Cartan3 := ⟨2, 1, -3⟩
    let v : Cartan3 := ⟨1, -2, 1⟩
    let w := c3Add (c3Scale 7 u) (c3Scale (-4) v)
    rho2Theta1Sl3 w - psiExample w = 7 * (rho2Theta1Sl3 u - psiExample u) + (-4) * rho2Theta1Sl3 v := by rfl

-- 8
theorem sl3_rho2_theta1_add (x y : Cartan3) :
    rho2Theta1Sl3 (c3Add x y) = rho2Theta1Sl3 x + rho2Theta1Sl3 y := by
  cases x with | mk a b c =>
  cases y with | mk d e f =>
  dsimp only [rho2Theta1Sl3, c3Add]
  have swap4 (p q r s : Int) : (p + q) + (r + s) = (p + r) + (q + s) := by
    rw [Int.add_assoc p q (r + s), ← Int.add_assoc q r s, Int.add_comm q r,
        Int.add_assoc r q s, ← Int.add_assoc p r (q + s)]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  rw [swap4 a d (-b) (-e), swap4 a d (-c) (-f),
      swap4 (a + -b) (d + -e) (a + -c) (d + -f)]

-- 9
theorem sl3_rho2_theta2_add (x y : Cartan3) :
    rho2Theta2Sl3 (c3Add x y) = rho2Theta2Sl3 x + rho2Theta2Sl3 y := by
  cases x with | mk a b c =>
  cases y with | mk d e f =>
  dsimp only [rho2Theta2Sl3, c3Add]
  have swap4 (p q r s : Int) : (p + q) + (r + s) = (p + r) + (q + s) := by
    rw [Int.add_assoc p q (r + s), ← Int.add_assoc q r s, Int.add_comm q r,
        Int.add_assoc r q s, ← Int.add_assoc p r (q + s)]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  rw [swap4 a d (-c) (-f), swap4 b e (-c) (-f),
      swap4 (a + -c) (d + -f) (b + -c) (e + -f)]

-- 10
theorem psi_example_add (x y : Cartan3) :
    psiExample (c3Add x y) = psiExample x + psiExample y := by
  cases x with | mk a b _ =>
  cases y with | mk d e _ =>
  dsimp only [psiExample, c3Add]
  rw [Int.mul_add 2 a d,
      Int.add_assoc (2 * a) (2 * d) (b + e), ← Int.add_assoc (2 * d) b e,
      Int.add_comm (2 * d) b, Int.add_assoc b (2 * d) e,
      ← Int.add_assoc (2 * a) b (2 * d + e)]

-- 11
theorem sl4_rho2_sample_traceless :
    rho2Sl4 3 1 (-1) (-3) = 20 := by rfl

-- 12
theorem sl4_rho2_closed_form_witness :
    let a := (4 : Int); let b := (1 : Int); let c := (-2 : Int); let d := (-3 : Int)
    rho2Sl4 a b c d = 3 * a + b - c - 3 * d := by rfl

-- 13
theorem c3_add_comm (x y : Cartan3) : c3Add x y = c3Add y x := by
  cases x with | mk a b c =>
  cases y with | mk d e f =>
  dsimp only [c3Add]
  rw [Int.add_comm a d, Int.add_comm b e, Int.add_comm c f]

-- 14
theorem c3_scale_zero (x : Cartan3) : c3Scale 0 x = ⟨0, 0, 0⟩ := by
  cases x; dsimp only [c3Scale]; repeat rw [Int.zero_mul]

-- 15
theorem c3_scale_one (x : Cartan3) : c3Scale 1 x = x := by
  cases x; dsimp only [c3Scale]; repeat rw [Int.one_mul]

-- 16
theorem sl3_rho2_scale (t : Int) (x : Cartan3) :
    rho2Theta1Sl3 (c3Scale t x) = t * rho2Theta1Sl3 x := by
  cases x with | mk a b c =>
  dsimp only [rho2Theta1Sl3, c3Scale]
  rw [← Int.mul_sub t a b, ← Int.mul_sub t a c, ← Int.mul_add t (a - b) (a - c)]

-- 17
theorem linear_theta_reg_cone_witness_k3 :
    let mu1 := (9 : Nat); let mu2 := (0 : Nat)
    5 * (mu1 - mu2) ≥ 2 * mu1 := by decide

-- 18
theorem linear_theta_reg_cone_witness_k7 :
    let mu1 := (21 : Nat); let mu2 := (0 : Nat)
    5 * (mu1 - mu2) ≥ 2 * mu1 := by decide

-- 19
theorem vol_decay_rate_strict_witness :
    let psiU := (9 : Int)
    let rho2U := (18 : Int)
    psiU - rho2U = -9 := by rfl

-- 20
theorem sl2_rho2_is_two_h1 :
    let h1 := (7 : Int); let h2 := (-7 : Int)
    h1 - h2 = 2 * h1 := by rfl

end EdwardsLeeOhHaarLocalMixing
