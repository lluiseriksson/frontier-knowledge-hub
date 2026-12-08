/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11159
  Chen & Yao — Fluid Vorticity Triple Decomposition Discriminant & Vieta Identities
  (20 theorems, Init-only).
-/

namespace TripleDecompVorticityIdentity

def vortZ (p g : Int) : Int := 2 * p + g

def psiMinus (p g : Int) : Int := p + g

def deltaDet (p g : Int) : Int := 4 * (p * psiMinus p g)

theorem td_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem vortZ_minus_repr (p g : Int) : 2 * psiMinus p g + (-g) = vortZ p g := by
  unfold psiMinus vortZ
  rw [Int.mul_add 2 p g, Int.add_assoc (2 * p) (2 * g) (-g)]
  rw [Int.two_mul g, Int.add_assoc g g (-g), Int.add_right_neg, Int.add_zero]

theorem psiSum_eq_vortZ (p g : Int) : p + psiMinus p g = vortZ p g := by
  unfold psiMinus vortZ
  rw [<- Int.add_assoc p p g, <- Int.two_mul p]

theorem disc_eq_gamma_sq (p g : Int) : vortZ p g * vortZ p g - deltaDet p g = g * g := by
  unfold vortZ deltaDet psiMinus
  rw [Int.add_mul (2 * p) g (2 * p + g), Int.mul_add (2 * p) (2 * p) g, Int.mul_add g (2 * p) g]
  rw [Int.mul_comm g (2 * p), Int.mul_add p p g]
  have h4 : (2 : Int) * 2 = 4 := rfl
  have hp2 : 2 * p * (2 * p) = 4 * (p * p) := by
    rw [Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p), Int.mul_assoc 2 p p, <- Int.mul_assoc 2 2 (p * p), h4]
  have hpg : 2 * p * g = 2 * (p * g) := Int.mul_assoc 2 p g
  have h4pg : 4 * (p * p + p * g) = 4 * (p * p) + 4 * (p * g) := Int.mul_add 4 (p * p) (p * g)
  have h24 : 2 * (p * g) + 2 * (p * g) = 4 * (p * g) := by
    have ht : (2 : Int) + 2 = 4 := rfl
    rw [<- Int.add_mul 2 2 (p * g), ht]
  rw [hp2, hpg, h4pg]
  have hL : (4 * (p * p) + 2 * (p * g)) + (2 * (p * g) + g * g) = (4 * (p * p) + 4 * (p * g)) + g * g := by
    rw [Int.add_assoc (4 * (p * p)) (2 * (p * g)) (2 * (p * g) + g * g)]
    rw [<- Int.add_assoc (2 * (p * g)) (2 * (p * g)) (g * g), h24]
    rw [<- Int.add_assoc (4 * (p * p)) (4 * (p * g)) (g * g)]
  rw [hL, Int.add_comm (4 * (p * p) + 4 * (p * g)) (g * g), Int.add_sub_cancel]

theorem disc_nonneg (p g : Int) : 0 <= vortZ p g * vortZ p g - deltaDet p g := by
  rw [disc_eq_gamma_sq]
  exact td_sq_nonneg g

theorem deltaDet_le_vortSq (p g : Int) : deltaDet p g <= vortZ p g * vortZ p g :=
  Int.le_of_sub_nonneg (disc_nonneg p g)

theorem pure_rigid_rot (p : Int) : deltaDet p 0 = vortZ p 0 * vortZ p 0 := by
  have h := disc_eq_gamma_sq p 0
  rw [Int.mul_zero 0] at h
  exact (Int.sub_eq_zero.mp h).symm

theorem pure_rigid_psi (p : Int) : psiMinus p 0 = p := by
  unfold psiMinus
  exact Int.add_zero p

theorem pure_shear_p0 (g : Int) : vortZ 0 g = g := by
  unfold vortZ
  rw [Int.mul_zero 2, Int.zero_add]

theorem pure_shear_delta0 (g : Int) : deltaDet 0 g = 0 := by
  unfold deltaDet
  rw [Int.zero_mul, Int.mul_zero]

theorem vortZ_neg (p g : Int) : vortZ (-p) (-g) = -(vortZ p g) := by
  unfold vortZ
  rw [Int.mul_neg 2 p, @Int.neg_add (2 * p) g]

theorem deltaDet_neg (p g : Int) : deltaDet (-p) (-g) = deltaDet p g := by
  unfold deltaDet psiMinus
  rw [<- @Int.neg_add p g, Int.neg_mul_neg]

theorem vortZ_scale (k p g : Int) : vortZ (k * p) (k * g) = k * vortZ p g := by
  unfold vortZ
  rw [<- Int.mul_assoc 2 k p, Int.mul_comm 2 k, Int.mul_assoc k 2 p, <- Int.mul_add k (2 * p) g]

theorem deltaDet_scale (k p g : Int) : deltaDet (k * p) (k * g) = k * k * deltaDet p g := by
  unfold deltaDet psiMinus
  rw [<- Int.mul_add k p g]
  have h1 : k * p * (k * (p + g)) = k * k * (p * (p + g)) := by
    rw [Int.mul_assoc k p (k * (p + g)), Int.mul_comm p (k * (p + g))]
    rw [Int.mul_assoc k (p + g) p, Int.mul_comm (p + g) p, <- Int.mul_assoc k k (p * (p + g))]
  rw [h1, <- Int.mul_assoc 4 (k * k) (p * (p + g)), Int.mul_comm 4 (k * k), Int.mul_assoc (k * k) 4 (p * (p + g))]

theorem psiDiff_eq_gamma (p g : Int) : psiMinus p g - p = g := by
  unfold psiMinus
  rw [Int.add_comm p g, Int.add_sub_cancel]

theorem vortZ_even_flip (p g : Int) : vortZ (p + g) (-g) = vortZ p g := by
  unfold vortZ
  rw [Int.mul_add 2 p g, Int.add_assoc (2 * p) (2 * g) (-g)]
  rw [Int.two_mul g, Int.add_assoc g g (-g), Int.add_right_neg, Int.add_zero]

theorem vortZ_sample : vortZ 3 5 = 11 := rfl

theorem psiMinus_sample : psiMinus 3 5 = 8 := rfl

theorem deltaDet_sample : deltaDet 3 5 = 96 := rfl

theorem disc_sample : vortZ 3 5 * vortZ 3 5 - deltaDet 3 5 = 25 := rfl

end TripleDecompVorticityIdentity
