/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11158
  Petruzzi et al. — Diffusion LM Affine Steering Shift Norm & Quadratic Regularizer
  (20 theorems, Init-only).
-/

namespace DiffusionLmAffineSteering

def steerShift2 (alpha dx dy : Int) : Int :=
  (alpha * dx) * (alpha * dx) + (alpha * dy) * (alpha * dy)

def steerPen (gamma alpha : Int) : Int := gamma * (alpha * alpha)

theorem dlm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem steerShift2_factored (alpha dx dy : Int) :
    steerShift2 alpha dx dy = (alpha * alpha) * (dx * dx + dy * dy) := by
  unfold steerShift2
  have hx : alpha * dx * (alpha * dx) = (alpha * alpha) * (dx * dx) := by
    rw [Int.mul_assoc alpha dx (alpha * dx), Int.mul_comm dx (alpha * dx)]
    rw [Int.mul_assoc alpha dx dx, <- Int.mul_assoc alpha alpha (dx * dx)]
  have hy : alpha * dy * (alpha * dy) = (alpha * alpha) * (dy * dy) := by
    rw [Int.mul_assoc alpha dy (alpha * dy), Int.mul_comm dy (alpha * dy)]
    rw [Int.mul_assoc alpha dy dy, <- Int.mul_assoc alpha alpha (dy * dy)]
  rw [hx, hy, <- Int.mul_add (alpha * alpha)]

theorem steerShift2_nonneg (alpha dx dy : Int) : 0 <= steerShift2 alpha dx dy :=
  Int.add_nonneg (dlm_sq_nonneg (alpha * dx)) (dlm_sq_nonneg (alpha * dy))

theorem steerShift2_zero_alpha (dx dy : Int) : steerShift2 0 dx dy = 0 := by
  rw [steerShift2_factored, Int.mul_zero 0, Int.zero_mul]

theorem steerShift2_zero_dir (alpha : Int) : steerShift2 alpha 0 0 = 0 := by
  rw [steerShift2_factored, Int.mul_zero 0, Int.add_zero, Int.mul_zero]

theorem steerShift2_even_alpha (alpha dx dy : Int) :
    steerShift2 (-alpha) dx dy = steerShift2 alpha dx dy := by
  rw [steerShift2_factored, steerShift2_factored, Int.neg_mul_neg]

theorem steerShift2_even_dir (alpha dx dy : Int) :
    steerShift2 alpha (-dx) (-dy) = steerShift2 alpha dx dy := by
  rw [steerShift2_factored, steerShift2_factored, Int.neg_mul_neg, Int.neg_mul_neg]

theorem steerShift2_scale_alpha (k alpha dx dy : Int) :
    steerShift2 (k * alpha) dx dy = k * k * steerShift2 alpha dx dy := by
  rw [steerShift2_factored, steerShift2_factored]
  have hk : k * alpha * (k * alpha) = k * k * (alpha * alpha) := by
    rw [Int.mul_assoc k alpha (k * alpha), Int.mul_comm alpha (k * alpha)]
    rw [Int.mul_assoc k alpha alpha, <- Int.mul_assoc k k (alpha * alpha)]
  rw [hk, Int.mul_assoc (k * k) (alpha * alpha) (dx * dx + dy * dy)]

theorem steerShift2_mono_alpha {a1 a2 dx dy : Int} (ha0 : 0 <= a1) (ha : a1 <= a2) :
    steerShift2 a1 dx dy <= steerShift2 a2 dx dy := by
  rw [steerShift2_factored, steerShift2_factored]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul ha ha ha0 (Int.le_trans ha0 ha))
    (Int.add_nonneg (dlm_sq_nonneg dx) (dlm_sq_nonneg dy))

theorem steerPen_nonneg {gamma alpha : Int} (hg : 0 <= gamma) : 0 <= steerPen gamma alpha :=
  Int.mul_nonneg hg (dlm_sq_nonneg alpha)

theorem steerPen_zero_gamma (alpha : Int) : steerPen 0 alpha = 0 := by
  unfold steerPen
  exact Int.zero_mul (alpha * alpha)

theorem steerPen_zero_alpha (gamma : Int) : steerPen gamma 0 = 0 := by
  unfold steerPen
  rw [Int.mul_zero 0, Int.mul_zero]

theorem steerPen_even_alpha (gamma alpha : Int) : steerPen gamma (-alpha) = steerPen gamma alpha := by
  unfold steerPen
  rw [Int.neg_mul_neg]

theorem steerPen_mono_gamma {g1 g2 alpha : Int} (hg : g1 <= g2) :
    steerPen g1 alpha <= steerPen g2 alpha := by
  unfold steerPen
  exact Int.mul_le_mul_of_nonneg_right hg (dlm_sq_nonneg alpha)

theorem steerPen_mono_alpha {gamma a1 a2 : Int} (hg : 0 <= gamma) (ha0 : 0 <= a1) (ha : a1 <= a2) :
    steerPen gamma a1 <= steerPen gamma a2 := by
  unfold steerPen
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul ha ha ha0 (Int.le_trans ha0 ha)) hg

theorem steerPen_scale_gamma (k gamma alpha : Int) :
    steerPen (k * gamma) alpha = k * steerPen gamma alpha := by
  unfold steerPen
  exact Int.mul_assoc k gamma (alpha * alpha)

theorem steerPen_scale_alpha (gamma k alpha : Int) :
    steerPen gamma (k * alpha) = k * k * steerPen gamma alpha := by
  unfold steerPen
  have hk : k * alpha * (k * alpha) = k * k * (alpha * alpha) := by
    rw [Int.mul_assoc k alpha (k * alpha), Int.mul_comm alpha (k * alpha)]
    rw [Int.mul_assoc k alpha alpha, <- Int.mul_assoc k k (alpha * alpha)]
  rw [hk, <- Int.mul_assoc gamma (k * k) (alpha * alpha), Int.mul_comm gamma (k * k)]
  rw [Int.mul_assoc (k * k) gamma (alpha * alpha)]

theorem steerShift2_sample : steerShift2 2 3 4 = 100 := rfl

theorem steerPen_sample : steerPen 3 4 = 48 := rfl

theorem steerPen_zero_sample : steerPen 0 7 = 0 := rfl

end DiffusionLmAffineSteering
