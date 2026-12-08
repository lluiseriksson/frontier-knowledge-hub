/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11280
  Wilson et al. — Acoustic Riemann Interface & Centered Finite-Diff Telescoping
  (20 theorems, Init-only).
-/

namespace AcousticCharacteristicFiniteDiff

def riemannP (pc z uc : Int) : Int := pc - z * uc

def centeredDiff2 (pNext pPrev : Int) : Int := pNext - pPrev

theorem riemannP_recover (pc z uc : Int) : riemannP pc z uc + z * uc = pc := by
  unfold riemannP
  rw [@Int.sub_eq_add_neg pc (z * uc), Int.add_assoc pc (-(z * uc)) (z * uc), Int.add_left_neg, Int.add_zero]

theorem riemannP_static (pc z : Int) : riemannP pc z 0 = pc := by
  unfold riemannP
  rw [Int.mul_zero, Int.sub_zero]

theorem riemannP_zero_imp (pc uc : Int) : riemannP pc 0 uc = pc := by
  unfold riemannP
  rw [Int.zero_mul, Int.sub_zero]

theorem riemannP_anti_uc {pc z u1 u2 : Int} (hz : 0 <= z) (hu : u1 <= u2) :
    riemannP pc z u2 <= riemannP pc z u1 :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hu hz) pc

theorem riemannP_mono_pc {p1 p2 z uc : Int} (hp : p1 <= p2) :
    riemannP p1 z uc <= riemannP p2 z uc :=
  Int.sub_le_sub_right hp (z * uc)

theorem riemannP_shift_pc (pc dp z uc : Int) :
    riemannP (pc + dp) z uc = riemannP pc z uc + dp := by
  unfold riemannP
  rw [@Int.sub_eq_add_neg (pc + dp) (z * uc), @Int.sub_eq_add_neg pc (z * uc)]
  rw [Int.add_assoc pc dp (-(z * uc)), Int.add_comm dp (-(z * uc)), <- Int.add_assoc pc (-(z * uc)) dp]

theorem centeredDiff2_const (p : Int) : centeredDiff2 p p = 0 := Int.sub_self p

theorem centeredDiff2_linear (p0 i step : Int) :
    centeredDiff2 (p0 + (i + 1) * step) (p0 + (i - 1) * step) = 2 * step := by
  unfold centeredDiff2
  rw [Int.add_sub_add_left]
  rw [Int.add_mul i 1 step, Int.sub_mul i 1 step, Int.one_mul]
  rw [@Int.sub_eq_add_neg (i * step + step) (i * step - step), @Int.neg_sub (i * step) step]
  rw [@Int.sub_eq_add_neg step (i * step)]
  rw [Int.add_assoc (i * step) step (step + -(i * step))]
  rw [<- Int.add_assoc step step (-(i * step)), Int.add_comm (step + step) (-(i * step))]
  rw [<- Int.add_assoc (i * step) (-(i * step)) (step + step), Int.add_right_neg, Int.zero_add]
  exact (Int.two_mul step).symm

theorem centeredDiff2_even_sum (p0 p2 p4 : Int) :
    centeredDiff2 p2 p0 + centeredDiff2 p4 p2 = centeredDiff2 p4 p0 := by
  unfold centeredDiff2
  rw [Int.add_comm (p2 - p0) (p4 - p2)]
  rw [@Int.sub_eq_add_neg p4 p2, @Int.sub_eq_add_neg p2 p0, @Int.sub_eq_add_neg p4 p0]
  rw [Int.add_assoc p4 (-p2) (p2 + -p0), <- Int.add_assoc (-p2) p2 (-p0), Int.add_left_neg, Int.zero_add]

theorem centeredDiff2_antisymm (a b : Int) : centeredDiff2 a b = -(centeredDiff2 b a) := by
  unfold centeredDiff2
  exact (Int.neg_sub b a).symm

theorem centeredDiff2_shift (a b c : Int) :
    centeredDiff2 (a + c) (b + c) = centeredDiff2 a b := Int.add_sub_add_right a c b

theorem centeredDiff2_mono_next {a1 a2 b : Int} (h : a1 <= a2) :
    centeredDiff2 a1 b <= centeredDiff2 a2 b := Int.sub_le_sub_right h b

theorem centeredDiff2_anti_prev {a b1 b2 : Int} (h : b1 <= b2) :
    centeredDiff2 a b2 <= centeredDiff2 a b1 := Int.sub_le_sub_left h a

theorem centeredDiff2_nonneg {a b : Int} (h : b <= a) : 0 <= centeredDiff2 a b :=
  Int.sub_nonneg_of_le h

theorem riemannP_nonneg {pc z uc : Int} (h : z * uc <= pc) : 0 <= riemannP pc z uc :=
  Int.sub_nonneg_of_le h

theorem riemannP_add_uc (pc z u1 u2 : Int) :
    riemannP pc z (u1 + u2) = riemannP pc z u1 - z * u2 := by
  unfold riemannP
  rw [Int.mul_add z u1 u2, @Int.sub_eq_add_neg pc (z * u1 + z * u2), @Int.neg_add (z * u1) (z * u2)]
  rw [<- Int.add_assoc pc (-(z * u1)) (-(z * u2)), <- @Int.sub_eq_add_neg pc (z * u1), <- @Int.sub_eq_add_neg (pc - z * u1) (z * u2)]

theorem riemannP_sample : riemannP 10 3 2 = 4 := rfl

theorem riemannP_static_sample : riemannP 10 3 0 = 10 := rfl

theorem centeredDiff2_sample : centeredDiff2 14 6 = 8 := rfl

theorem centeredDiff2_const_sample : centeredDiff2 5 5 = 0 := rfl

end AcousticCharacteristicFiniteDiff
