/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11031
  Anene et al. — Honeycomb Hubbard Dispersion |f(k)|^2 = 3 + g(k) Dirac Identity
  (20 theorems, Init-only).
-/

namespace HoneycombHubbardDirac

def fSq (c1 s1 c2 s2 : Int) : Int :=
  (1 + c1 + c2) * (1 + c1 + c2) + (s1 + s2) * (s1 + s2)

def gDisp (c1 s1 c2 s2 : Int) : Int :=
  2 * c1 + 2 * c2 + 2 * (c1 * c2 + s1 * s2)

def phaseNorm (c s : Int) : Int := c * c + s * s

theorem hc_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem hc_sqAdd_expand (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem fSq_general_id (c1 s1 c2 s2 : Int) :
    fSq c1 s1 c2 s2 = 1 + phaseNorm c1 s1 + phaseNorm c2 s2 + gDisp c1 s1 c2 s2 := by
  unfold fSq phaseNorm gDisp
  rw [Int.add_assoc 1 c1 c2, hc_sqAdd_expand 1 (c1 + c2), hc_sqAdd_expand c1 c2, hc_sqAdd_expand s1 s2]
  rw [Int.one_mul 1, Int.one_mul (c1 + c2), Int.mul_add 2 c1 c2, Int.mul_add 2 (c1 * c2) (s1 * s2)]
  rw [<- Int.add_assoc (1 + (c1 * c1 + c2 * c2 + 2 * (c1 * c2))) (2 * c1) (2 * c2)]
  have hL1 : (1 + (c1 * c1 + c2 * c2 + 2 * (c1 * c2)) + 2 * c1 + 2 * c2) + (s1 * s1 + s2 * s2 + 2 * (s1 * s2)) =
      (1 + (c1 * c1 + s1 * s1) + (c2 * c2 + s2 * s2)) + (2 * c1 + 2 * c2 + (2 * (c1 * c2) + 2 * (s1 * s2))) := by
    rw [Int.add_assoc (1 + (c1 * c1 + c2 * c2 + 2 * (c1 * c2)) + 2 * c1) (2 * c2) _]
    rw [<- Int.add_assoc 1 (c1 * c1 + c2 * c2) (2 * (c1 * c2))]
    rw [Int.add_assoc (1 + (c1 * c1 + c2 * c2) + 2 * (c1 * c2)) (2 * c1) (2 * c2 + (s1 * s1 + s2 * s2 + 2 * (s1 * s2)))]
    rw [Int.add_assoc (1 + (c1 * c1 + c2 * c2)) (2 * (c1 * c2)) _]
    rw [Int.add_comm (2 * (c1 * c2)) (2 * c1 + (2 * c2 + (s1 * s1 + s2 * s2 + 2 * (s1 * s2))))]
    rw [Int.add_assoc (2 * c1) (2 * c2 + (s1 * s1 + s2 * s2 + 2 * (s1 * s2))) (2 * (c1 * c2))]
    rw [Int.add_assoc (2 * c2) (s1 * s1 + s2 * s2 + 2 * (s1 * s2)) (2 * (c1 * c2))]
    rw [Int.add_assoc (s1 * s1 + s2 * s2) (2 * (s1 * s2)) (2 * (c1 * c2))]
    rw [Int.add_comm (2 * (s1 * s2)) (2 * (c1 * c2))]
    rw [Int.add_comm (s1 * s1 + s2 * s2) (2 * (c1 * c2) + 2 * (s1 * s2))]
    rw [<- Int.add_assoc (2 * c2) (2 * (c1 * c2) + 2 * (s1 * s2)) (s1 * s1 + s2 * s2)]
    rw [<- Int.add_assoc (2 * c1) (2 * c2 + (2 * (c1 * c2) + 2 * (s1 * s2))) (s1 * s1 + s2 * s2)]
    rw [Int.add_comm (2 * c1 + (2 * c2 + (2 * (c1 * c2) + 2 * (s1 * s2)))) (s1 * s1 + s2 * s2)]
    rw [<- Int.add_assoc (1 + (c1 * c1 + c2 * c2)) (s1 * s1 + s2 * s2) (2 * c1 + (2 * c2 + (2 * (c1 * c2) + 2 * (s1 * s2))))]
    rw [Int.add_assoc 1 (c1 * c1 + c2 * c2) (s1 * s1 + s2 * s2)]
    have hmid : (c1 * c1 + c2 * c2) + (s1 * s1 + s2 * s2) = (c1 * c1 + s1 * s1) + (c2 * c2 + s2 * s2) := by
      rw [Int.add_assoc (c1 * c1) (c2 * c2) (s1 * s1 + s2 * s2), Int.add_comm (c2 * c2) (s1 * s1 + s2 * s2)]
      rw [Int.add_assoc (s1 * s1) (s2 * s2) (c2 * c2), Int.add_comm (s2 * s2) (c2 * c2)]
      rw [<- Int.add_assoc (c1 * c1) (s1 * s1) (c2 * c2 + s2 * s2)]
    rw [hmid, <- Int.add_assoc 1 (c1 * c1 + s1 * s1) (c2 * c2 + s2 * s2)]
    rw [<- Int.add_assoc (2 * c1) (2 * c2) (2 * (c1 * c2) + 2 * (s1 * s2))]
  exact hL1

theorem fSq_unit_eq_three_plus_g {c1 s1 c2 s2 : Int}
    (h1 : phaseNorm c1 s1 = 1) (h2 : phaseNorm c2 s2 = 1) :
    fSq c1 s1 c2 s2 = 3 + gDisp c1 s1 c2 s2 := by
  rw [fSq_general_id, h1, h2]
  rfl

theorem fSq_nonneg (c1 s1 c2 s2 : Int) : 0 <= fSq c1 s1 c2 s2 :=
  Int.add_nonneg (hc_sq_nonneg _) (hc_sq_nonneg _)

theorem gDisp_ge_neg_three {c1 s1 c2 s2 : Int}
    (h1 : phaseNorm c1 s1 = 1) (h2 : phaseNorm c2 s2 = 1) :
    -3 <= gDisp c1 s1 c2 s2 := by
  have h := fSq_nonneg c1 s1 c2 s2
  rw [fSq_unit_eq_three_plus_g h1 h2] at h
  have h2 := Int.add_le_add_left h (-3)
  rw [Int.add_zero, <- Int.add_assoc (-3 : Int) 3 (gDisp c1 s1 c2 s2), Int.add_left_neg, Int.zero_add] at h2
  exact h2

theorem gDisp_symm (c1 s1 c2 s2 : Int) : gDisp c2 s2 c1 s1 = gDisp c1 s1 c2 s2 := by
  unfold gDisp
  rw [Int.mul_comm c2 c1, Int.mul_comm s2 s1, Int.add_comm (2 * c2) (2 * c1)]

theorem fSq_symm (c1 s1 c2 s2 : Int) : fSq c2 s2 c1 s1 = fSq c1 s1 c2 s2 := by
  unfold fSq
  rw [Int.add_assoc 1 c2 c1, Int.add_comm c2 c1, <- Int.add_assoc 1 c1 c2, Int.add_comm s2 s1]

theorem gDisp_gamma_pt : gDisp 1 0 1 0 = 6 := rfl

theorem fSq_gamma_pt : fSq 1 0 1 0 = 9 := rfl

theorem fSq_gamma_eq_three_plus_g : fSq 1 0 1 0 = 3 + gDisp 1 0 1 0 := rfl

theorem phaseNorm_unit_one_zero : phaseNorm 1 0 = 1 := rfl

theorem phaseNorm_nonneg (c s : Int) : 0 <= phaseNorm c s :=
  Int.add_nonneg (hc_sq_nonneg c) (hc_sq_nonneg s)

theorem gDisp_neg_phases (c1 s1 c2 s2 : Int) :
    gDisp (-c1) (-s1) (-c2) (-s2) = -(2 * c1 + 2 * c2) + 2 * (c1 * c2 + s1 * s2) := by
  unfold gDisp
  rw [Int.mul_neg 2 c1, Int.mul_neg 2 c2, Int.neg_mul_neg c1 c2, Int.neg_mul_neg s1 s2]
  rw [<- @Int.neg_add (2 * c1) (2 * c2)]

theorem gDisp_conj_invar (c1 s1 c2 s2 : Int) : gDisp c1 (-s1) c2 (-s2) = gDisp c1 s1 c2 s2 := by
  unfold gDisp
  rw [Int.neg_mul_neg s1 s2]

theorem fSq_conj_invar (c1 s1 c2 s2 : Int) : fSq c1 (-s1) c2 (-s2) = fSq c1 s1 c2 s2 := by
  unfold fSq
  rw [<- @Int.neg_add s1 s2, Int.neg_mul_neg (s1 + s2) (s1 + s2)]

theorem gDisp_m_pt : gDisp (-1) 0 (-1) 0 = -2 := rfl

theorem fSq_m_pt : fSq (-1) 0 (-1) 0 = 1 := rfl

theorem fSq_zero_phases : fSq 0 0 0 0 = 1 := rfl

theorem phaseNorm_scale (k c s : Int) : phaseNorm (k * c) (k * s) = k * k * phaseNorm c s := by
  unfold phaseNorm
  have hk : forall z : Int, (k * z) * (k * z) = k * k * (z * z) := by
    intro z
    rw [Int.mul_assoc k z (k * z), Int.mul_comm z (k * z), Int.mul_assoc k z z, <- Int.mul_assoc k k (z * z)]
  rw [hk c, hk s, <- Int.mul_add (k * k) (c * c) (s * s)]

end HoneycombHubbardDirac
