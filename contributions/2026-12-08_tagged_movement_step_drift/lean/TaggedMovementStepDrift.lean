/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11227
  Ahmadian, Boone & Chiu — Tagged Movement Remaining Horizon & Displacement Norm
  (20 theorems, Init-only).
-/

namespace TaggedMovementStepDrift

def remHorizon (totT t : Int) : Int := totT - (t - 1)

def dispSq (step c s : Int) : Int :=
  (step * c) * (step * c) + (step * s) * (step * s)

theorem move_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem remHorizon_eq (totT t : Int) : remHorizon totT t = totT - t + 1 := by
  unfold remHorizon
  rw [@Int.sub_eq_add_neg totT (t - 1), @Int.neg_sub t 1, @Int.sub_eq_add_neg 1 t]
  rw [Int.add_comm 1 (-t), <- Int.add_assoc totT (-t) 1, <- @Int.sub_eq_add_neg totT t]

theorem remHorizon_terminal (totT : Int) : remHorizon totT totT = 1 := by
  rw [remHorizon_eq, Int.sub_self, Int.zero_add]

theorem remHorizon_start (totT : Int) : remHorizon totT 1 = totT := by
  unfold remHorizon
  rw [Int.sub_self, Int.sub_zero]

theorem remHorizon_nonneg {totT t : Int} (h : t <= totT) : 1 <= remHorizon totT t := by
  rw [remHorizon_eq]
  have hn := Int.sub_nonneg_of_le h
  have ha := Int.add_le_add_right hn 1
  rw [Int.zero_add] at ha
  exact ha

theorem remHorizon_pos {totT t : Int} (h : t <= totT) : 0 < remHorizon totT t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (remHorizon_nonneg h)

theorem remHorizon_step_decay (totT t : Int) :
    remHorizon totT (t + 1) + 1 = remHorizon totT t := by
  rw [remHorizon_eq totT (t + 1), remHorizon_eq totT t]
  rw [@Int.sub_eq_add_neg totT (t + 1), @Int.neg_add t 1]
  rw [<- Int.add_assoc totT (-t) (-1), Int.add_assoc (totT + -t) (-1) 1]
  rw [Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg totT t]

theorem remHorizon_anti_t {totT t1 t2 : Int} (h : t1 <= t2) :
    remHorizon totT t2 <= remHorizon totT t1 := by
  unfold remHorizon
  exact Int.sub_le_sub_left (Int.sub_le_sub_right h 1) totT

theorem remHorizon_mono_T {t1 t2 t : Int} (h : t1 <= t2) :
    remHorizon t1 t <= remHorizon t2 t := by
  unfold remHorizon
  exact Int.sub_le_sub_right h (t - 1)

theorem dispSq_factor (step c s : Int) :
    dispSq step c s = step * step * (c * c + s * s) := by
  unfold dispSq
  have h1 : (step * c) * (step * c) = step * step * (c * c) := by
    rw [Int.mul_assoc step c (step * c), Int.mul_comm c (step * c)]
    rw [Int.mul_assoc step c c, <- Int.mul_assoc step step (c * c)]
  have h2 : (step * s) * (step * s) = step * step * (s * s) := by
    rw [Int.mul_assoc step s (step * s), Int.mul_comm s (step * s)]
    rw [Int.mul_assoc step s s, <- Int.mul_assoc step step (s * s)]
  rw [h1, h2, <- Int.mul_add (step * step) (c * c) (s * s)]

theorem dispSq_unit {step c s : Int} (hu : c * c + s * s = 1) :
    dispSq step c s = step * step := by
  rw [dispSq_factor, hu, Int.mul_one]

theorem dispSq_nonneg (step c s : Int) : 0 <= dispSq step c s :=
  Int.add_nonneg (move_sq_nonneg (step * c)) (move_sq_nonneg (step * s))

theorem dispSq_even_step (step c s : Int) : dispSq (-step) c s = dispSq step c s := by
  unfold dispSq
  rw [Int.neg_mul step c, Int.neg_mul step s, Int.neg_mul_neg, Int.neg_mul_neg]

theorem dispSq_even_dir (step c s : Int) : dispSq step (-c) (-s) = dispSq step c s := by
  unfold dispSq
  rw [Int.mul_neg step c, Int.mul_neg step s, Int.neg_mul_neg, Int.neg_mul_neg]

theorem dispSq_zero_step (c s : Int) : dispSq 0 c s = 0 := by
  unfold dispSq
  rw [Int.zero_mul c, Int.zero_mul s, Int.mul_zero, Int.add_zero]

theorem dispSq_axis_x (step : Int) : dispSq step 1 0 = step * step := by
  unfold dispSq
  rw [Int.mul_one, Int.mul_zero step, Int.mul_zero, Int.add_zero]

theorem dispSq_axis_y (step : Int) : dispSq step 0 1 = step * step := by
  unfold dispSq
  rw [Int.mul_one, Int.mul_zero step, Int.mul_zero, Int.zero_add]

theorem dispSq_symm_cs (step c s : Int) : dispSq step c s = dispSq step s c :=
  Int.add_comm ((step * c) * (step * c)) ((step * s) * (step * s))

theorem remHorizon_sample : remHorizon 10 4 = 7 := rfl

theorem dispSq_sample : dispSq 5 3 4 = 625 := rfl

end TaggedMovementStepDrift
