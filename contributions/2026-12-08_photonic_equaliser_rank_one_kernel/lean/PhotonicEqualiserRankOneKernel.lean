/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11161
  Van Assche & Bienstman — Integrated Photonic Equaliser Complex Interference Identity
  (20 theorems, Init-only).
-/

namespace PhotonicEqualiserRankOneKernel

def cNorm2 (u v : Int) : Int := u * u + v * v

def pdPower (u1 v1 u2 v2 : Int) : Int := cNorm2 (u1 + u2) (v1 + v2)

def pdInterf (u1 v1 u2 v2 : Int) : Int :=
  cNorm2 u1 v1 + cNorm2 u2 v2 + 2 * (u1 * u2 + v1 * v2)

theorem ph_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem cNorm2_nonneg (u v : Int) : 0 <= cNorm2 u v :=
  Int.add_nonneg (ph_sq_nonneg u) (ph_sq_nonneg v)

theorem cNorm2_swap (u v : Int) : cNorm2 u v = cNorm2 v u := by
  unfold cNorm2
  rw [Int.add_comm (u * u) (v * v)]

theorem cNorm2_phase_i (u v : Int) : cNorm2 (-v) u = cNorm2 u v := by
  unfold cNorm2
  rw [Int.neg_mul_neg, Int.add_comm (v * v) (u * u)]

theorem cNorm2_conj (u v : Int) : cNorm2 u (-v) = cNorm2 u v := by
  unfold cNorm2
  rw [Int.neg_mul_neg]

theorem cNorm2_neg (u v : Int) : cNorm2 (-u) (-v) = cNorm2 u v := by
  unfold cNorm2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem cNorm2_zero : cNorm2 0 0 = 0 := rfl

theorem cNorm2_scale (k u v : Int) : cNorm2 (k * u) (k * v) = k * k * cNorm2 u v := by
  unfold cNorm2
  have hu : k * u * (k * u) = k * k * (u * u) := by
    rw [Int.mul_assoc k u (k * u), Int.mul_comm u (k * u), Int.mul_assoc k u u, <- Int.mul_assoc k k (u * u)]
  have hv : k * v * (k * v) = k * k * (v * v) := by
    rw [Int.mul_assoc k v (k * v), Int.mul_comm v (k * v), Int.mul_assoc k v v, <- Int.mul_assoc k k (v * v)]
  rw [hu, hv, <- Int.mul_add (k * k)]

theorem pdPower_nonneg (u1 v1 u2 v2 : Int) : 0 <= pdPower u1 v1 u2 v2 :=
  cNorm2_nonneg (u1 + u2) (v1 + v2)

theorem pdPower_eq_pdInterf (u1 v1 u2 v2 : Int) :
    pdPower u1 v1 u2 v2 = pdInterf u1 v1 u2 v2 := by
  unfold pdPower pdInterf cNorm2
  rw [Int.add_mul u1 u2 (u1 + u2), Int.mul_add u1 u1 u2, Int.mul_add u2 u1 u2, Int.mul_comm u2 u1]
  rw [Int.add_mul v1 v2 (v1 + v2), Int.mul_add v1 v1 v2, Int.mul_add v2 v1 v2, Int.mul_comm v2 v1]
  rw [Int.mul_add 2 (u1 * u2) (v1 * v2), Int.two_mul (u1 * u2), Int.two_mul (v1 * v2)]
  have sqs : forall a b : Int, (a * a + a * b) + (a * b + b * b) = (a * a + b * b) + (a * b + a * b) := by
    intro a b
    rw [Int.add_comm (a * b) (b * b), Int.add_assoc (a * a) (a * b) (b * b + a * b)]
    rw [<- Int.add_assoc (a * b) (b * b) (a * b), Int.add_comm (a * b) (b * b)]
    rw [Int.add_assoc (b * b) (a * b) (a * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [sqs u1 u2, sqs v1 v2]
  rw [Int.add_assoc (u1 * u1 + u2 * u2) (u1 * u2 + u1 * u2) ((v1 * v1 + v2 * v2) + (v1 * v2 + v1 * v2))]
  rw [<- Int.add_assoc (u1 * u2 + u1 * u2) (v1 * v1 + v2 * v2) (v1 * v2 + v1 * v2)]
  rw [Int.add_comm (u1 * u2 + u1 * u2) (v1 * v1 + v2 * v2)]
  rw [Int.add_assoc (v1 * v1 + v2 * v2) (u1 * u2 + u1 * u2) (v1 * v2 + v1 * v2)]
  rw [<- Int.add_assoc (u1 * u1 + u2 * u2) (v1 * v1 + v2 * v2) ((u1 * u2 + u1 * u2) + (v1 * v2 + v1 * v2))]
  have hswap : (u1 * u1 + u2 * u2) + (v1 * v1 + v2 * v2) = (u1 * u1 + v1 * v1) + (u2 * u2 + v2 * v2) := by
    rw [Int.add_assoc (u1 * u1) (u2 * u2) (v1 * v1 + v2 * v2)]
    rw [<- Int.add_assoc (u2 * u2) (v1 * v1) (v2 * v2), Int.add_comm (u2 * u2) (v1 * v1)]
    rw [Int.add_assoc (v1 * v1) (u2 * u2) (v2 * v2), <- Int.add_assoc (u1 * u1) (v1 * v1) (u2 * u2 + v2 * v2)]
  rw [hswap]

theorem pdPower_destructive (u v : Int) : pdPower u v (-u) (-v) = 0 := by
  unfold pdPower cNorm2
  rw [Int.add_right_neg, Int.add_right_neg, Int.mul_zero, Int.add_zero]

theorem pdPower_constructive (u v : Int) : pdPower u v u v = 4 * cNorm2 u v := by
  unfold pdPower cNorm2
  rw [<- Int.two_mul u, <- Int.two_mul v]
  have h4 : (2 : Int) * 2 = 4 := rfl
  have hu : 2 * u * (2 * u) = 4 * (u * u) := by
    rw [Int.mul_assoc 2 u (2 * u), Int.mul_comm u (2 * u), Int.mul_assoc 2 u u, <- Int.mul_assoc 2 2 (u * u), h4]
  have hv : 2 * v * (2 * v) = 4 * (v * v) := by
    rw [Int.mul_assoc 2 v (2 * v), Int.mul_comm v (2 * v), Int.mul_assoc 2 v v, <- Int.mul_assoc 2 2 (v * v), h4]
  rw [hu, hv, <- Int.mul_add 4 (u * u) (v * v)]

theorem pdPower_swap_modes (u1 v1 u2 v2 : Int) : pdPower u1 v1 u2 v2 = pdPower u2 v2 u1 v1 := by
  unfold pdPower
  rw [Int.add_comm u1 u2, Int.add_comm v1 v2]

theorem pdPower_single_mode1 (u1 v1 : Int) : pdPower u1 v1 0 0 = cNorm2 u1 v1 := by
  unfold pdPower
  rw [Int.add_zero, Int.add_zero]

theorem pdPower_single_mode2 (u2 v2 : Int) : pdPower 0 0 u2 v2 = cNorm2 u2 v2 := by
  unfold pdPower
  rw [Int.zero_add, Int.zero_add]

theorem pdPower_orthog {u1 v1 u2 v2 : Int} (h : u1 * u2 + v1 * v2 = 0) :
    pdInterf u1 v1 u2 v2 = cNorm2 u1 v1 + cNorm2 u2 v2 := by
  unfold pdInterf
  rw [h, Int.mul_zero 2, Int.add_zero]

theorem pdPower_global_phase_i (u1 v1 u2 v2 : Int) :
    pdPower (-v1) u1 (-v2) u2 = pdPower u1 v1 u2 v2 := by
  unfold pdPower
  rw [<- @Int.neg_add v1 v2, cNorm2_swap (- (v1 + v2)) (u1 + u2), cNorm2_conj]

theorem pdPower_scale (k u1 v1 u2 v2 : Int) :
    pdPower (k * u1) (k * v1) (k * u2) (k * v2) = k * k * pdPower u1 v1 u2 v2 := by
  unfold pdPower
  rw [<- Int.mul_add k u1 u2, <- Int.mul_add k v1 v2, cNorm2_scale]

theorem cNorm2_sample : cNorm2 3 4 = 25 := rfl

theorem pdPower_sample : pdPower 1 2 3 4 = 52 := rfl

end PhotonicEqualiserRankOneKernel
