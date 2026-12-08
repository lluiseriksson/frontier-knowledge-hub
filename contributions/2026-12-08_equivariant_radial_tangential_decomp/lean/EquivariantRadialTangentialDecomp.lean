/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11198
  Borgi, Severino, Rubbi & Liò — O(3) Equivariant Radial-Tangential Operator Norm
  (20 theorems, Init-only).
-/

namespace EquivariantRadialTangentialDecomp

def opNorm2 (a b p t : Int) : Int :=
  (a * p + b * t) * (a * p + b * t)

def pythOrth (a b p t : Int) : Int :=
  a * a * (p * p) + b * b * (t * t) + 2 * (a * b * (p * t))

theorem eqv_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem opNorm2_eq_pythOrth (a b p t : Int) :
    opNorm2 a b p t = pythOrth a b p t := by
  unfold opNorm2 pythOrth
  rw [Int.add_mul (a * p) (b * t) (a * p + b * t)]
  rw [Int.mul_add (a * p) (a * p) (b * t), Int.mul_add (b * t) (a * p) (b * t)]
  have h1 : (a * p) * (a * p) = a * a * (p * p) := by
    rw [Int.mul_assoc a p (a * p), Int.mul_comm p (a * p), Int.mul_assoc a p p, <- Int.mul_assoc a a (p * p)]
  have h2 : (b * t) * (b * t) = b * b * (t * t) := by
    rw [Int.mul_assoc b t (b * t), Int.mul_comm t (b * t), Int.mul_assoc b t t, <- Int.mul_assoc b b (t * t)]
  have hc : (a * p) * (b * t) = a * b * (p * t) := by
    rw [Int.mul_assoc a p (b * t), <- Int.mul_assoc p b t, Int.mul_comm p b, Int.mul_assoc b p t, <- Int.mul_assoc a b (p * t)]
  have hcm : (b * t) * (a * p) = a * b * (p * t) := by
    rw [Int.mul_comm (b * t) (a * p)]
    exact hc
  rw [h1, h2, hc, hcm]
  rw [Int.add_assoc (a * a * (p * p)) (a * b * (p * t)) (a * b * (p * t) + b * b * (t * t))]
  rw [<- Int.add_assoc (a * b * (p * t)) (a * b * (p * t)) (b * b * (t * t))]
  rw [Int.add_comm (a * b * (p * t) + a * b * (p * t)) (b * b * (t * t))]
  rw [<- Int.add_assoc (a * a * (p * p)) (b * b * (t * t)) (a * b * (p * t) + a * b * (p * t))]
  rw [<- Int.two_mul (a * b * (p * t))]

theorem opNorm2_orthogonal {a b p t : Int} (ho : p * t = 0) :
    opNorm2 a b p t = a * a * (p * p) + b * b * (t * t) := by
  rw [opNorm2_eq_pythOrth]
  unfold pythOrth
  rw [ho, Int.mul_zero (a * b), Int.mul_zero 2, Int.add_zero]

theorem opNorm2_pure_radial (a b p : Int) : opNorm2 a b p 0 = a * a * (p * p) := by
  rw [opNorm2_orthogonal (Int.mul_zero p), Int.mul_zero 0, Int.mul_zero (b * b), Int.add_zero]

theorem opNorm2_pure_tangential (a b t : Int) : opNorm2 a b 0 t = b * b * (t * t) := by
  rw [opNorm2_orthogonal (Int.zero_mul t), Int.mul_zero 0, Int.mul_zero (a * a), Int.zero_add]

theorem opNorm2_isotropic (c p t : Int) :
    opNorm2 c c p t = c * c * ((p + t) * (p + t)) := by
  unfold opNorm2
  rw [<- Int.mul_add c p t]
  rw [Int.mul_assoc c (p + t) (c * (p + t)), Int.mul_comm (p + t) (c * (p + t))]
  rw [Int.mul_assoc c (p + t) (p + t), <- Int.mul_assoc c c ((p + t) * (p + t))]

theorem opNorm2_nonneg (a b p t : Int) : 0 <= opNorm2 a b p t :=
  eqv_sq_nonneg (a * p + b * t)

theorem opNorm2_even_coeff (a b p t : Int) : opNorm2 (-a) (-b) p t = opNorm2 a b p t := by
  unfold opNorm2
  rw [Int.neg_mul a p, Int.neg_mul b t, <- @Int.neg_add (a * p) (b * t), Int.neg_mul_neg]

theorem opNorm2_even_vec (a b p t : Int) : opNorm2 a b (-p) (-t) = opNorm2 a b p t := by
  unfold opNorm2
  rw [Int.mul_neg a p, Int.mul_neg b t, <- @Int.neg_add (a * p) (b * t), Int.neg_mul_neg]

theorem opNorm2_swap (a b p t : Int) : opNorm2 a b p t = opNorm2 b a t p := by
  unfold opNorm2
  rw [Int.add_comm (a * p) (b * t)]

theorem opNorm2_zero_map (p t : Int) : opNorm2 0 0 p t = 0 := by
  unfold opNorm2
  rw [Int.zero_mul p, Int.zero_mul t, Int.add_zero, Int.mul_zero]

theorem opNorm2_mono_a_radial {a1 a2 p : Int} (ha0 : 0 <= a1) (ha : a1 <= a2) (b : Int) :
    opNorm2 a1 b p 0 <= opNorm2 a2 b p 0 := by
  rw [opNorm2_pure_radial, opNorm2_pure_radial]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul ha ha ha0 (Int.le_trans ha0 ha)) (eqv_sq_nonneg p)

theorem opNorm2_mono_b_tan {a b1 b2 t : Int} (hb0 : 0 <= b1) (hb : b1 <= b2) :
    opNorm2 a b1 0 t <= opNorm2 a b2 0 t := by
  rw [opNorm2_pure_tangential, opNorm2_pure_tangential]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul hb hb hb0 (Int.le_trans hb0 hb)) (eqv_sq_nonneg t)

theorem pythOrth_even_a (a b p t : Int) (ho : p * t = 0) :
    pythOrth (-a) b p t = pythOrth a b p t := by
  unfold pythOrth
  rw [ho, Int.mul_zero (a * b), Int.mul_zero (-a * b), Int.mul_zero 2, Int.neg_mul_neg]

theorem pythOrth_nonneg {a b p t : Int} (_ho : p * t = 0) : 0 <= pythOrth a b p t := by
  rw [<- opNorm2_eq_pythOrth]
  exact opNorm2_nonneg a b p t

theorem opNorm2_radial_ge_zero (a b p : Int) : 0 <= opNorm2 a b p 0 :=
  opNorm2_nonneg a b p 0

theorem opNorm2_tan_ge_zero (a b t : Int) : 0 <= opNorm2 a b 0 t :=
  opNorm2_nonneg a b 0 t

theorem opNorm2_sample : opNorm2 3 2 5 4 = 529 := rfl

theorem opNorm2_rad_sample : opNorm2 3 2 5 0 = 225 := rfl

theorem opNorm2_tan_sample : opNorm2 3 2 0 4 = 64 := rfl

end EquivariantRadialTangentialDecomp
