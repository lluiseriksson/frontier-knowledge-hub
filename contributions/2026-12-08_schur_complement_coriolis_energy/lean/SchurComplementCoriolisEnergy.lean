/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11289
  Barone — Rotational-Internal Schur Complement & Coriolis Completion of Square
  (20 theorems, Init-only).
-/

namespace SchurComplementCoriolisEnergy

def t2Raw (i c g om qd : Int) : Int :=
  i * (om * om) + 2 * (om * (c * qd)) + g * (qd * qd)

def t2Complete (i c g om qd : Int) : Int :=
  (i * om + c * qd) * (i * om + c * qd) + (i * g - c * c) * (qd * qd)

def schurNum (i g c : Int) : Int := i * g - c * c

theorem cor_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem coriolis_complete_square (i c g om qd : Int) :
    i * t2Raw i c g om qd = t2Complete i c g om qd := by
  unfold t2Raw t2Complete
  rw [Int.mul_add i (i * (om * om) + 2 * (om * (c * qd))) (g * (qd * qd))]
  rw [Int.mul_add i (i * (om * om)) (2 * (om * (c * qd)))]
  rw [Int.add_mul (i * om) (c * qd) (i * om + c * qd)]
  rw [Int.mul_add (i * om) (i * om) (c * qd), Int.mul_add (c * qd) (i * om) (c * qd)]
  rw [Int.sub_mul (i * g) (c * c) (qd * qd)]
  have hm1 : i * (i * (om * om)) = (i * om) * (i * om) := by
    rw [<- Int.mul_assoc i i (om * om), <- Int.mul_assoc (i * i) om om]
    rw [Int.mul_assoc i i om, Int.mul_comm i (i * om), Int.mul_assoc (i * om) i om]
  have hm2 : i * (2 * (om * (c * qd))) = (i * om) * (c * qd) + (c * qd) * (i * om) := by
    rw [Int.mul_comm (c * qd) (i * om), <- Int.two_mul ((i * om) * (c * qd))]
    rw [<- Int.mul_assoc i 2 (om * (c * qd)), Int.mul_comm i 2, Int.mul_assoc 2 i (om * (c * qd))]
    rw [<- Int.mul_assoc i om (c * qd)]
  have hm3 : (c * qd) * (c * qd) = (c * c) * (qd * qd) := by
    rw [Int.mul_assoc c qd (c * qd), <- Int.mul_assoc qd c qd, Int.mul_comm qd c, Int.mul_assoc c qd qd, <- Int.mul_assoc c c (qd * qd)]
  rw [hm1, hm2, hm3, <- Int.mul_assoc i g (qd * qd)]
  rw [@Int.sub_eq_add_neg ((i * g) * (qd * qd)) ((c * c) * (qd * qd))]
  rw [<- Int.add_assoc ((i * om) * (i * om) + (i * om) * (c * qd)) ((c * qd) * (i * om)) ((c * c) * (qd * qd))]
  rw [Int.add_assoc ((i * om) * (i * om) + (i * om) * (c * qd) + (c * qd) * (i * om)) ((c * c) * (qd * qd)) ((i * g) * (qd * qd) + -((c * c) * (qd * qd)))]
  rw [Int.add_comm ((i * g) * (qd * qd)) (-((c * c) * (qd * qd)))]
  rw [<- Int.add_assoc ((c * c) * (qd * qd)) (-((c * c) * (qd * qd))) ((i * g) * (qd * qd)), Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc ((i * om) * (i * om)) ((i * om) * (c * qd)) ((c * qd) * (i * om))]

theorem t2Complete_nonneg {i c g : Int} (hs : 0 <= schurNum i g c) (om qd : Int) :
    0 <= t2Complete i c g om qd :=
  Int.add_nonneg (cor_sq_nonneg (i * om + c * qd)) (Int.mul_nonneg hs (cor_sq_nonneg qd))

theorem schurNum_nonneg {i g c : Int} (h : c * c <= i * g) : 0 <= schurNum i g c :=
  Int.sub_nonneg_of_le h

theorem schurNum_le_ig (i g c : Int) : schurNum i g c <= i * g :=
  Int.sub_le_self (i * g) (cor_sq_nonneg c)

theorem schurNum_decoupled (i g : Int) : schurNum i g 0 = i * g := by
  unfold schurNum
  rw [Int.mul_zero, Int.sub_zero]

theorem schurNum_even_c (i g c : Int) : schurNum i g (-c) = schurNum i g c := by
  unfold schurNum
  rw [Int.neg_mul_neg c c]

theorem schurNum_mono_g {i g1 g2 c : Int} (hi : 0 <= i) (hg : g1 <= g2) :
    schurNum i g1 c <= schurNum i g2 c :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hg hi) (c * c)

theorem schurNum_mono_i {i1 i2 g c : Int} (hi : i1 <= i2) (hg : 0 <= g) :
    schurNum i1 g c <= schurNum i2 g c :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hi hg) (c * c)

theorem t2Raw_rest (i c g : Int) : t2Raw i c g 0 0 = 0 := by
  unfold t2Raw
  rw [Int.mul_zero c, Int.mul_zero 0, Int.mul_zero i, Int.mul_zero 2, Int.mul_zero g, Int.add_zero, Int.add_zero]

theorem t2Raw_pure_rot (i c g om : Int) : t2Raw i c g om 0 = i * (om * om) := by
  unfold t2Raw
  rw [Int.mul_zero c, Int.mul_zero om, Int.mul_zero 2, Int.mul_zero 0, Int.mul_zero g, Int.add_zero, Int.add_zero]

theorem t2Raw_pure_lam (i c g qd : Int) : t2Raw i c g 0 qd = g * (qd * qd) := by
  unfold t2Raw
  rw [Int.mul_zero 0, Int.mul_zero i, Int.zero_mul (c * qd), Int.mul_zero 2, Int.add_zero, Int.zero_add]

theorem t2Raw_decoupled (i g om qd : Int) : t2Raw i 0 g om qd = i * (om * om) + g * (qd * qd) := by
  unfold t2Raw
  rw [Int.zero_mul, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem t2Raw_decoupled_nonneg {i g : Int} (hi : 0 <= i) (hg : 0 <= g) (om qd : Int) :
    0 <= t2Raw i 0 g om qd := by
  rw [t2Raw_decoupled]
  exact Int.add_nonneg (Int.mul_nonneg hi (cor_sq_nonneg om)) (Int.mul_nonneg hg (cor_sq_nonneg qd))

theorem t2Raw_even (i c g om qd : Int) : t2Raw i c g (-om) (-qd) = t2Raw i c g om qd := by
  unfold t2Raw
  rw [Int.neg_mul_neg om om, Int.neg_mul_neg qd qd, Int.mul_neg c qd, Int.neg_mul_neg om (c * qd)]

theorem t2Complete_rest (i c g : Int) : t2Complete i c g 0 0 = 0 := by
  unfold t2Complete
  rw [Int.mul_zero i, Int.mul_zero c, Int.add_zero, Int.mul_zero 0, Int.zero_add, Int.mul_zero (i * g - c * c)]

theorem schurNum_sample : schurNum 4 3 2 = 8 := rfl

theorem t2Raw_sample : t2Raw 4 2 3 1 1 = 11 := rfl

theorem t2Complete_sample : t2Complete 4 2 3 1 1 = 44 := rfl

theorem t2Raw_decoupled_sample : t2Raw 4 0 3 2 1 = 19 := rfl

end SchurComplementCoriolisEnergy
