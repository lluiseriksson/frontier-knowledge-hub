/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11200
  Pioquinto et al. — Neutron Whispering Gallery Centrifugal Barrier & State Weights
  (20 theorems, Init-only).
-/

namespace NeutronWgsCentrifugalBarrier

def centPotNum (m v z : Int) : Int := m * (v * v) * z

def totalWgsNum (uCent uWall : Int) : Int := uWall + uCent

theorem wgs_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem centPotNum_surface (m v : Int) : centPotNum m v 0 = 0 :=
  Int.mul_zero (m * (v * v))

theorem centPotNum_even_v (m v z : Int) : centPotNum m (-v) z = centPotNum m v z := by
  unfold centPotNum
  rw [Int.neg_mul_neg]

theorem centPotNum_nonneg {m v z : Int} (hm : 0 <= m) (hz : 0 <= z) :
    0 <= centPotNum m v z :=
  Int.mul_nonneg (Int.mul_nonneg hm (wgs_sq_nonneg v)) hz

theorem centPotNum_nonpos_interior {m v z : Int} (hm : 0 <= m) (hz : z <= 0) :
    centPotNum m v z <= 0 := by
  unfold centPotNum
  have hn : 0 <= -(m * (v * v) * z) := by
    rw [<- Int.mul_neg (m * (v * v)) z]
    exact Int.mul_nonneg (Int.mul_nonneg hm (wgs_sq_nonneg v)) (Int.neg_nonneg_of_nonpos hz)
  have hle := Int.neg_le_neg hn
  rw [Int.neg_zero, Int.neg_neg] at hle
  exact hle

theorem centPotNum_mono_z {m v z1 z2 : Int} (hm : 0 <= m) (hz : z1 <= z2) :
    centPotNum m v z1 <= centPotNum m v z2 :=
  Int.mul_le_mul_of_nonneg_left hz (Int.mul_nonneg hm (wgs_sq_nonneg v))

theorem centPotNum_mono_v {m v1 v2 z : Int} (hm : 0 <= m) (hv0 : 0 <= v1) (hv : v1 <= v2) (hz : 0 <= z) :
    centPotNum m v1 z <= centPotNum m v2 z :=
  Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hv hv hv0 (Int.le_trans hv0 hv)) hm)
    hz

theorem centPotNum_add_z (m v z1 z2 : Int) :
    centPotNum m v (z1 + z2) = centPotNum m v z1 + centPotNum m v z2 :=
  Int.mul_add (m * (v * v)) z1 z2

theorem centPotNum_zero_vel (m z : Int) : centPotNum m 0 z = 0 := by
  unfold centPotNum
  rw [Int.mul_zero 0, Int.mul_zero m, Int.zero_mul]

theorem totalWgsNum_surface (uWall : Int) : totalWgsNum 0 uWall = uWall :=
  Int.add_zero uWall

theorem totalWgsNum_nonneg {uCent uWall : Int} (hc : 0 <= uCent) (hw : 0 <= uWall) :
    0 <= totalWgsNum uCent uWall :=
  Int.add_nonneg hw hc

theorem totalWgsNum_ge_wall {uCent uWall : Int} (hc : 0 <= uCent) :
    uWall <= totalWgsNum uCent uWall :=
  Int.le_add_of_nonneg_right hc

theorem totalWgsNum_ge_cent {uCent uWall : Int} (hw : 0 <= uWall) :
    uCent <= totalWgsNum uCent uWall :=
  Int.le_add_of_nonneg_left hw

theorem totalWgsNum_mono_z {m v z1 z2 uWall : Int} (hm : 0 <= m) (hz : z1 <= z2) :
    totalWgsNum (centPotNum m v z1) uWall <= totalWgsNum (centPotNum m v z2) uWall :=
  Int.add_le_add_left (centPotNum_mono_z hm hz) uWall

theorem totalWgsNum_mono_wall {uCent w1 w2 : Int} (hw : w1 <= w2) :
    totalWgsNum uCent w1 <= totalWgsNum uCent w2 :=
  Int.add_le_add_right hw uCent

theorem totalWgsNum_shift_wall (uCent uWall c : Int) :
    totalWgsNum uCent (uWall + c) = totalWgsNum uCent uWall + c := by
  unfold totalWgsNum
  rw [Int.add_assoc uWall c uCent, Int.add_comm c uCent, <- Int.add_assoc uWall uCent c]

theorem centPotNum_neg_z (m v z : Int) : centPotNum m v (-z) = -(centPotNum m v z) :=
  Int.mul_neg (m * (v * v)) z

theorem centPotNum_sample : centPotNum 1 6 3 = 108 := rfl

theorem centPotNum_zero_sample : centPotNum 2 10 0 = 0 := rfl

theorem totalWgsNum_sample : totalWgsNum 108 45 = 153 := rfl

end NeutronWgsCentrifugalBarrier
