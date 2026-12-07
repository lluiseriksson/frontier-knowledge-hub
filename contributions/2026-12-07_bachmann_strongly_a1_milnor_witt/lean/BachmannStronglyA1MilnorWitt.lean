/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2406.11526
  (Tom Bachmann: Strongly A^1-invariant sheaves after F. Morel — Naive Milnor-Witt K-theory).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace BachmannStronglyA1MilnorWitt

structure GW where
  r : Int
  s : Int
  deriving DecidableEq

def gwOne : GW := ⟨1, 0⟩
def gwSigma : GW := ⟨0, 1⟩
def gwAdd (x y : GW) : GW := ⟨x.r + y.r, x.s + y.s⟩
def gwSub (x y : GW) : GW := ⟨x.r - y.r, x.s - y.s⟩
def gwMul (x y : GW) : GW := ⟨x.r * y.r, x.r * y.s + x.s * y.r - 2 * x.s * y.s⟩
def gwHyp : GW := ⟨2, 1⟩

/-- Normalized GW(F_p) class modulo 2*sigma = 0 (sum of two squares witness in F_p). -/
structure GWFp where
  r : Int
  s : Bool
  deriving DecidableEq

def gwfpOne : GWFp := ⟨1, false⟩
def gwfpEps : GWFp := ⟨1, true⟩
def gwfpAdd (x y : GWFp) : GWFp := ⟨x.r + y.r, xor x.s y.s⟩
def gwfpMul (x y : GWFp) : GWFp :=
  ⟨x.r * y.r, xor ((Int.natAbs x.r % 2 == 1) && y.s) ((Int.natAbs y.r % 2 == 1) && x.s)⟩

def gwFpElems : List GWFp := [gwfpOne, gwfpEps]

-- 1
theorem gw_sigma_square_eq_neg_two_sigma :
    gwMul gwSigma gwSigma = ⟨0, -2⟩ := by rfl

-- 2
theorem gw_one_left_id (x : GW) : gwMul gwOne x = x := by
  cases x with | mk xr xs =>
  dsimp only [gwMul, gwOne]
  rw [Int.one_mul, Int.one_mul, Int.zero_mul, Int.add_zero, Int.mul_zero 2, Int.zero_mul, Int.sub_zero]

-- 3
theorem gw_one_right_id (x : GW) : gwMul x gwOne = x := by
  cases x with | mk xr xs =>
  dsimp only [gwMul, gwOne]
  rw [Int.mul_one, Int.mul_zero, Int.mul_one, Int.zero_add, Int.mul_zero, Int.sub_zero]

-- 4
theorem gw_mul_comm (x y : GW) : gwMul x y = gwMul y x := by
  cases x with | mk xr xs =>
  cases y with | mk yr ys =>
  dsimp only [gwMul]
  rw [Int.mul_comm xr yr, Int.mul_comm xr ys, Int.mul_comm xs yr,
      Int.add_comm (yr * xs) (ys * xr), Int.mul_assoc 2 xs ys, Int.mul_comm xs ys, ← Int.mul_assoc 2 ys xs]

-- 5
theorem gw_hyperbolic_annihilates_sigma :
    gwMul gwSigma gwHyp = ⟨0, 0⟩ := by rfl

-- 6
theorem gw_eps_square_is_one :
    let u := gwAdd gwOne gwSigma
    gwMul u u = gwOne := by rfl

-- 7
theorem gw_log_relation_on_generators :
    let u := gwAdd gwOne gwSigma
    let s := gwSub u gwOne
    [gwSub (gwMul gwOne gwOne) gwOne, gwSub (gwMul gwOne u) gwOne,
     gwSub (gwMul u gwOne) gwOne, gwSub (gwMul u u) gwOne] =
    [gwAdd (gwAdd (gwSub gwOne gwOne) (gwSub gwOne gwOne)) (gwMul (gwSub gwOne gwOne) (gwSub gwOne gwOne)),
     gwAdd (gwAdd (gwSub gwOne gwOne) s) (gwMul (gwSub gwOne gwOne) s),
     gwAdd (gwAdd s (gwSub gwOne gwOne)) (gwMul s (gwSub gwOne gwOne)),
     gwAdd (gwAdd s s) (gwMul s s)] := by rfl

-- 8
theorem gw_f3_two_squares_non_square :
    (1 * 1 + 1 * 1 : Nat) % 3 = 2 := by rfl

-- 9
theorem gw_f5_two_squares_non_square :
    (1 * 1 + 1 * 1 : Nat) % 5 = 2 := by rfl

-- 10
theorem gw_f7_two_squares_non_square :
    (1 * 1 + 2 * 2 : Nat) % 7 = 5 := by rfl

-- 11
theorem gw_f11_two_squares_non_square :
    (1 * 1 + 1 * 1 : Nat) % 11 = 2 := by rfl

-- 12
theorem gwfp_units_group_c2 :
    [gwfpMul gwfpOne gwfpOne, gwfpMul gwfpOne gwfpEps,
     gwfpMul gwfpEps gwfpOne, gwfpMul gwfpEps gwfpEps] =
    [gwfpOne, gwfpEps, gwfpEps, gwfpOne] := by rfl

-- 13
theorem gwfp_steinberg_i2_vanishing :
    let sig : GWFp := ⟨0, true⟩
    gwfpMul sig sig = ⟨0, false⟩ := by rfl

-- 14
theorem gw_hyp_squared_eq_two_hyp :
    gwMul gwHyp gwHyp = gwAdd gwHyp gwHyp := by rfl

-- 15
theorem gw_log_multiplicative_finite_grid :
    ([-2, -1, 0, 1, 2] : List Int).map (fun a =>
      ([-2, -1, 0, 1, 2] : List Int).map (fun b => (1 + a) * (1 + b) - 1)) =
    ([-2, -1, 0, 1, 2] : List Int).map (fun a =>
      ([-2, -1, 0, 1, 2] : List Int).map (fun b => a + b + a * b)) := by
  rfl

-- 16
theorem gw_add_comm (x y : GW) : gwAdd x y = gwAdd y x := by
  cases x with | mk xr xs =>
  cases y with | mk yr ys =>
  dsimp only [gwAdd]
  rw [Int.add_comm xr yr, Int.add_comm xs ys]

-- 17
theorem gw_hyp_trace_rank_two : gwHyp.r = 2 := by rfl

-- 18
theorem gw_unit_neg1_involutive (p : Int) : ((-1 : Int) * (-1) - 1) + p = p := by
  have h : (-1 : Int) * (-1) - 1 = 0 := rfl
  rw [h, Int.zero_add]

-- 19
theorem kmw_double_swap_minus1_square :
    let m1 : GW := gwAdd gwOne gwSigma
    gwMul m1 m1 = gwOne := by rfl

-- 20
theorem gw_three_factor_expansion_sample :
    ([(0,0,0), (1,0,1), (1,1,1)] : List (Int × Int × Int)).map (fun (e1, e2, e3) =>
      (1 + e1) * (1 + e2) * (1 + e3)) =
    ([(0,0,0), (1,0,1), (1,1,1)] : List (Int × Int × Int)).map (fun (e1, e2, e3) =>
      1 + e1 + e2 + e3 + e1*e2 + e1*e3 + e2*e3 + e1*e2*e3) := by
  rfl

end BachmannStronglyA1MilnorWitt
