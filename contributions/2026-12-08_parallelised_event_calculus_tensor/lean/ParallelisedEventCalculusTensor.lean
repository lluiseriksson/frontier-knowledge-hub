/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11401
  Mantenoglou et al. — Parallelised Inference in the Event Calculus
  (20 theorems, Init-only).
-/

namespace ParallelisedEventCalculusTensor

def ecSlope (pNotTerm pInitNotTerm : Int) : Int := pNotTerm - pInitNotTerm

def ecAffine (pNotTerm pInitNotTerm pInit x : Int) : Int :=
  ecSlope pNotTerm pInitNotTerm * x + pInit

def ecCompA (a2 a1 : Int) : Int := a2 * a1

def ecCompB (a2 b2 b1 : Int) : Int := a2 * b1 + b2

theorem ecSlope_nonneg {pNT pINT : Int} (h : pINT <= pNT) : 0 <= ecSlope pNT pINT :=
  Int.sub_nonneg_of_le h

theorem ecSlope_zero (p : Int) : ecSlope p p = 0 := Int.sub_self p

theorem ecSlope_zero_initNotTerm (p : Int) : ecSlope p 0 = p := Int.sub_zero p

theorem ecSlope_mono_notTerm {a b q : Int} (h : a <= b) : ecSlope a q <= ecSlope b q :=
  Int.sub_le_sub_right h q

theorem ecSlope_anti_initNotTerm {p a b : Int} (h : a <= b) : ecSlope p b <= ecSlope p a :=
  Int.sub_le_sub_left h p

theorem ecAffine_zero_x (pNT pINT pInit : Int) : ecAffine pNT pINT pInit 0 = pInit := by
  unfold ecAffine
  rw [Int.mul_zero, Int.zero_add]

theorem ecAffine_zero_slope (p pInit x : Int) : ecAffine p p pInit x = pInit := by
  unfold ecAffine
  rw [ecSlope_zero, Int.zero_mul, Int.zero_add]

theorem ecAffine_unit_slope (pInit x : Int) : ecAffine 1 0 pInit x = x + pInit := by
  unfold ecAffine ecSlope
  rw [Int.sub_zero, Int.one_mul]

theorem ecAffine_one_x (pNT pINT pInit : Int) :
    ecAffine pNT pINT pInit 1 = ecSlope pNT pINT + pInit := by
  unfold ecAffine
  rw [Int.mul_one]

theorem ecAffine_mono_x {pNT pINT pInit x1 x2 : Int}
    (hs : 0 <= ecSlope pNT pINT) (hx : x1 <= x2) :
    ecAffine pNT pINT pInit x1 <= ecAffine pNT pINT pInit x2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hx hs) pInit

theorem ecAffine_mono_init {pNT pINT p1 p2 x : Int} (hi : p1 <= p2) :
    ecAffine pNT pINT p1 x <= ecAffine pNT pINT p2 x :=
  Int.add_le_add_left hi (ecSlope pNT pINT * x)

theorem ecAffine_nonneg {pNT pINT pInit x : Int}
    (hs : 0 <= ecSlope pNT pINT) (hx : 0 <= x) (hi : 0 <= pInit) :
    0 <= ecAffine pNT pINT pInit x :=
  Int.add_nonneg (Int.mul_nonneg hs hx) hi

theorem ecAffine_le_unit {pNT pINT pInit x : Int}
    (hs : 0 <= ecSlope pNT pINT) (hx : x <= 1) (hb : ecSlope pNT pINT + pInit <= 1) :
    ecAffine pNT pINT pInit x <= 1 := by
  unfold ecAffine
  have hm := Int.mul_le_mul_of_nonneg_left hx hs
  rw [Int.mul_one] at hm
  exact Int.le_trans (Int.add_le_add_right hm pInit) hb

theorem ecCompA_assoc (a3 a2 a1 : Int) : ecCompA a3 (ecCompA a2 a1) = ecCompA (ecCompA a3 a2) a1 :=
  (Int.mul_assoc a3 a2 a1).symm

theorem ecComp_two_steps (a2 b2 a1 b1 x : Int) :
    a2 * (a1 * x + b1) + b2 = ecCompA a2 a1 * x + ecCompB a2 b2 b1 := by
  unfold ecCompA ecCompB
  rw [Int.mul_add a2 (a1 * x) b1, <- Int.mul_assoc a2 a1 x, Int.add_assoc (a2 * a1 * x) (a2 * b1) b2]

theorem ecCompA_zero_left (a1 : Int) : ecCompA 0 a1 = 0 := Int.zero_mul a1

theorem ecCompB_zero_a2 (b2 b1 : Int) : ecCompB 0 b2 b1 = b2 := by
  unfold ecCompB
  rw [Int.zero_mul, Int.zero_add]

theorem ecAffine_sample1 : ecAffine 4 1 2 3 = 11 := rfl

theorem ecCompA_sample : ecCompA 3 4 = 12 := rfl

theorem ecCompB_sample : ecCompB 3 2 5 = 17 := rfl

end ParallelisedEventCalculusTensor
