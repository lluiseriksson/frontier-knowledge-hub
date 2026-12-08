/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11216
  Lopez-Barajas et al. — SURA Differential ASV Thruster Allocation Inversion
  (20 theorems, Init-only).
-/

namespace AsvThrusterAllocationInvertibility

def surgeF (f1 f2 : Int) : Int := f1 + f2

def yawTau (y1 y2 f1 f2 : Int) : Int := -(y1 * f1) - y2 * f2

def allocDet (y1 y2 : Int) : Int := y1 - y2

def invF1Num (y2 fTot tau : Int) : Int := -(y2 * fTot) - tau

def invF2Num (y1 fTot tau : Int) : Int := y1 * fTot + tau

theorem invF1Num_exact (y1 y2 f1 f2 : Int) :
    invF1Num y2 (surgeF f1 f2) (yawTau y1 y2 f1 f2) = allocDet y1 y2 * f1 := by
  unfold invF1Num surgeF yawTau allocDet
  rw [Int.mul_add y2 f1 f2, @Int.neg_add (y2 * f1) (y2 * f2)]
  rw [@Int.sub_eq_add_neg (-(y1 * f1)) (y2 * f2)]
  rw [@Int.sub_eq_add_neg (-(y2 * f1) + -(y2 * f2)) (-(y1 * f1) + -(y2 * f2))]
  rw [@Int.neg_add (-(y1 * f1)) (-(y2 * f2)), Int.neg_neg (y1 * f1), Int.neg_neg (y2 * f2)]
  rw [Int.add_assoc (-(y2 * f1)) (-(y2 * f2)) (y1 * f1 + y2 * f2)]
  rw [Int.add_comm (y1 * f1) (y2 * f2), <- Int.add_assoc (-(y2 * f2)) (y2 * f2) (y1 * f1)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_comm (-(y2 * f1)) (y1 * f1)]
  rw [<- @Int.sub_eq_add_neg (y1 * f1) (y2 * f1), <- Int.sub_mul y1 y2 f1]

theorem invF2Num_exact (y1 y2 f1 f2 : Int) :
    invF2Num y1 (surgeF f1 f2) (yawTau y1 y2 f1 f2) = allocDet y1 y2 * f2 := by
  unfold invF2Num surgeF yawTau allocDet
  rw [Int.mul_add y1 f1 f2]
  rw [@Int.sub_eq_add_neg (-(y1 * f1)) (y2 * f2)]
  rw [Int.add_assoc (y1 * f1) (y1 * f2) (-(y1 * f1) + -(y2 * f2))]
  rw [Int.add_comm (y1 * f2) (-(y1 * f1) + -(y2 * f2))]
  rw [Int.add_assoc (-(y1 * f1)) (-(y2 * f2)) (y1 * f2)]
  rw [<- Int.add_assoc (y1 * f1) (-(y1 * f1)) (-(y2 * f2) + y1 * f2)]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(y2 * f2)) (y1 * f2)]
  rw [<- @Int.sub_eq_add_neg (y1 * f2) (y2 * f2), <- Int.sub_mul y1 y2 f2]

theorem inv_sum_conserved (y1 y2 fTot tau : Int) :
    invF1Num y2 fTot tau + invF2Num y1 fTot tau = allocDet y1 y2 * fTot := by
  unfold invF1Num invF2Num allocDet
  rw [@Int.sub_eq_add_neg (-(y2 * fTot)) tau]
  rw [Int.add_assoc (-(y2 * fTot)) (-tau) (y1 * fTot + tau)]
  rw [Int.add_comm (y1 * fTot) tau, <- Int.add_assoc (-tau) tau (y1 * fTot)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_comm (-(y2 * fTot)) (y1 * fTot)]
  rw [<- @Int.sub_eq_add_neg (y1 * fTot) (y2 * fTot), <- Int.sub_mul y1 y2 fTot]

theorem symmetric_pure_surge (y f : Int) : yawTau (-y) y f f = 0 := by
  unfold yawTau
  rw [Int.neg_mul y f, Int.neg_neg, Int.sub_self]

theorem symmetric_spot_turn (_y f : Int) : surgeF f (-f) = 0 :=
  Int.add_right_neg f

theorem symmetric_spot_torque (y f : Int) : yawTau (-y) y f (-f) = 2 * (y * f) := by
  unfold yawTau
  rw [Int.neg_mul y f, Int.neg_neg, Int.mul_neg y f]
  rw [@Int.sub_eq_add_neg (y * f) (-(y * f)), Int.neg_neg, <- Int.two_mul (y * f)]

theorem surgeF_comm (f1 f2 : Int) : surgeF f1 f2 = surgeF f2 f1 :=
  Int.add_comm f1 f2

theorem surgeF_zero : surgeF 0 0 = 0 := rfl

theorem yawTau_zero (y1 y2 : Int) : yawTau y1 y2 0 0 = 0 := by
  unfold yawTau
  rw [Int.mul_zero, Int.mul_zero, Int.neg_zero, Int.sub_zero]

theorem surgeF_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    surgeF a1 b1 <= surgeF a2 b2 :=
  Int.add_le_add ha hb

theorem allocDet_antisymm (y1 y2 : Int) : allocDet y1 y2 = -(allocDet y2 y1) := by
  unfold allocDet
  exact (Int.neg_sub y2 y1).symm

theorem allocDet_symmetric_rig (y : Int) : allocDet y (-y) = 2 * y := by
  unfold allocDet
  rw [@Int.sub_eq_add_neg y (-y), Int.neg_neg, <- Int.two_mul y]

theorem allocDet_coincident_singularity (y : Int) : allocDet y y = 0 :=
  Int.sub_self y

theorem surgeF_nonneg {f1 f2 : Int} (h1 : 0 <= f1) (h2 : 0 <= f2) : 0 <= surgeF f1 f2 :=
  Int.add_nonneg h1 h2

theorem allocDet_mono_y1 {a b y2 : Int} (h : a <= b) : allocDet a y2 <= allocDet b y2 :=
  Int.sub_le_sub_right h y2

theorem allocDet_anti_y2 {y1 a b : Int} (h : a <= b) : allocDet y1 b <= allocDet y1 a :=
  Int.sub_le_sub_left h y1

theorem invF1Num_symmetric (y fTot tau : Int) :
    invF1Num y fTot tau = -(y * fTot + tau) := by
  unfold invF1Num
  rw [@Int.sub_eq_add_neg (-(y * fTot)) tau, <- @Int.neg_add (y * fTot) tau]

theorem surgeF_sample : surgeF 30 30 = 60 := rfl

theorem yawTau_sample : yawTau (-1) 1 18 (-18) = 36 := rfl

theorem allocDet_sample : allocDet (-1) 1 = -2 := rfl

end AsvThrusterAllocationInvertibility
