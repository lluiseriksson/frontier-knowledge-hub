/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11232
  Bikbaev, Pankin & Maksimov — UGR Port Radiation Rate Conservation
  (20 theorems, Init-only).
-/

namespace UgrPortCouplingUnitarity

def duRaw (tau onePlusRho c2 s2 : Int) : Int :=
  tau * tau * c2 + onePlusRho * onePlusRho * s2

def ddRaw (tau onePlusRho c2 s2 : Int) : Int :=
  onePlusRho * onePlusRho * c2 + tau * tau * s2

def unitFactor (rho tau : Int) : Int :=
  tau * tau + (1 + rho) * (1 + rho)

theorem ugr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem onePlusRho_sq_expand (rho : Int) :
    (1 + rho) * (1 + rho) = 1 + 2 * rho + rho * rho := by
  rw [Int.add_mul 1 rho (1 + rho), Int.mul_add 1 1 rho, Int.mul_add rho 1 rho]
  rw [Int.one_mul, Int.one_mul, Int.mul_one, Int.two_mul rho]
  rw [<- Int.add_assoc (1 + rho) rho (rho * rho), Int.add_assoc 1 rho rho]

theorem unitFactor_unitary {rho tau : Int} (hu : rho * rho + tau * tau = 1) :
    unitFactor rho tau = 2 * (1 + rho) := by
  unfold unitFactor
  rw [onePlusRho_sq_expand rho]
  rw [Int.add_comm (1 + 2 * rho) (rho * rho), <- Int.add_assoc (tau * tau) (rho * rho) (1 + 2 * rho)]
  rw [Int.add_comm (tau * tau) (rho * rho), hu, Int.mul_add 2 1 rho, Int.mul_one]
  rw [<- Int.add_assoc 1 1 (2 * rho), show (1 : Int) + 1 = 2 from rfl]

theorem ports_sum_factor (tau opr c2 s2 : Int) :
    duRaw tau opr c2 s2 + ddRaw tau opr c2 s2 = (tau * tau + opr * opr) * (c2 + s2) := by
  unfold duRaw ddRaw
  rw [Int.add_assoc (tau * tau * c2) (opr * opr * s2) (opr * opr * c2 + tau * tau * s2)]
  rw [Int.add_comm (opr * opr * s2) (opr * opr * c2 + tau * tau * s2)]
  rw [Int.add_assoc (opr * opr * c2) (tau * tau * s2) (opr * opr * s2)]
  rw [<- Int.add_assoc (tau * tau * c2) (opr * opr * c2) (tau * tau * s2 + opr * opr * s2)]
  rw [<- Int.add_mul (tau * tau) (opr * opr) c2, <- Int.add_mul (tau * tau) (opr * opr) s2]
  rw [<- Int.mul_add (tau * tau + opr * opr) c2 s2]

theorem ports_sum_conserved {rho tau c2 s2 : Int}
    (hu : rho * rho + tau * tau = 1) (ht : c2 + s2 = 1) :
    duRaw tau (1 + rho) c2 s2 + ddRaw tau (1 + rho) c2 s2 = 2 * (1 + rho) := by
  rw [ports_sum_factor, ht, Int.mul_one]
  exact unitFactor_unitary hu

theorem duRaw_symm_swap (tau opr c2 s2 : Int) :
    duRaw tau opr c2 s2 = ddRaw tau opr s2 c2 := by
  unfold duRaw ddRaw
  rw [Int.add_comm]

theorem duRaw_ugr_zero : duRaw 0 2 1 0 = 0 := rfl

theorem ddRaw_ugr_max : ddRaw 0 2 1 0 = 4 := rfl

theorem duRaw_ugr_exact (opr c2 : Int) : duRaw 0 opr c2 0 = 0 := by
  unfold duRaw
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem ddRaw_ugr_exact (opr c2 : Int) : ddRaw 0 opr c2 0 = opr * opr * c2 := by
  unfold ddRaw
  rw [Int.mul_zero, Int.add_zero]

theorem duRaw_nonneg {c2 s2 : Int} (hc : 0 <= c2) (hs : 0 <= s2) (tau opr : Int) :
    0 <= duRaw tau opr c2 s2 :=
  Int.add_nonneg (Int.mul_nonneg (ugr_sq_nonneg tau) hc) (Int.mul_nonneg (ugr_sq_nonneg opr) hs)

theorem ddRaw_nonneg {c2 s2 : Int} (hc : 0 <= c2) (hs : 0 <= s2) (tau opr : Int) :
    0 <= ddRaw tau opr c2 s2 :=
  Int.add_nonneg (Int.mul_nonneg (ugr_sq_nonneg opr) hc) (Int.mul_nonneg (ugr_sq_nonneg tau) hs)

theorem duRaw_even_tau (tau opr c2 s2 : Int) : duRaw (-tau) opr c2 s2 = duRaw tau opr c2 s2 := by
  unfold duRaw
  rw [Int.neg_mul_neg]

theorem ddRaw_even_tau (tau opr c2 s2 : Int) : ddRaw (-tau) opr c2 s2 = ddRaw tau opr c2 s2 := by
  unfold ddRaw
  rw [Int.neg_mul_neg]

theorem duRaw_equal_angles (tau opr cs : Int) :
    duRaw tau opr cs cs = (tau * tau + opr * opr) * cs := by
  unfold duRaw
  rw [<- Int.add_mul (tau * tau) (opr * opr) cs]

theorem ddRaw_equal_angles (tau opr cs : Int) :
    ddRaw tau opr cs cs = duRaw tau opr cs cs := by
  unfold ddRaw duRaw
  rw [Int.add_comm]

theorem unitFactor_nonneg (rho tau : Int) : 0 <= unitFactor rho tau :=
  Int.add_nonneg (ugr_sq_nonneg tau) (ugr_sq_nonneg (1 + rho))

theorem duRaw_mono_c2 {tau opr c1 c2 s2 : Int} (h : c1 <= c2) :
    duRaw tau opr c1 s2 <= duRaw tau opr c2 s2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (ugr_sq_nonneg tau)) (opr * opr * s2)

theorem ddRaw_mono_c2 {tau opr c1 c2 s2 : Int} (h : c1 <= c2) :
    ddRaw tau opr c1 s2 <= ddRaw tau opr c2 s2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (ugr_sq_nonneg opr)) (tau * tau * s2)

theorem unitFactor_sample : unitFactor 1 0 = 4 := rfl

end UgrPortCouplingUnitarity
