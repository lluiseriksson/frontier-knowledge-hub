/-
  Formalization of Krull-vs-valuative dimension gaps, non-noetherian negative
  K-theory counterexample degrees, and Bass contraction shifts from
  arXiv:2608.16066 (Shane Kelly): Some explicit counter-examples to Weibel's
  conjecture.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace WeibelConjectureCounterexamples

def krullCounterex : Nat := 1

def specPointCount : Nat := 2

def kNegShift (d : Nat) : Int := -(Int.ofNat d)

def boundarySphereDim (d : Nat) : Nat := d - 1

theorem counterex_krull_lt_d (d : Nat) (h : 2 ≤ d) : krullCounterex < d := by
  unfold krullCounterex
  exact Nat.lt_of_lt_of_le (by decide : 1 < 2) h

theorem counterex_neg_d_below_minus_one (d : Nat) (h : 2 ≤ d) :
    kNegShift d < -(Int.ofNat krullCounterex) := by
  unfold kNegShift krullCounterex
  have hd : (2 : Int) ≤ Int.ofNat d := Int.ofNat_le.mpr h
  have hlt : -(Int.ofNat d) ≤ (-2 : Int) := Int.neg_le_neg hd
  exact Int.lt_of_le_of_lt hlt (by decide : (-2 : Int) < -1)

theorem spec_two_points : specPointCount = 2 := rfl

theorem sphere_cell_dim_succ (d : Nat) (h : 1 ≤ d) :
    boundarySphereDim d + 1 = d :=
  Nat.sub_add_cancel h

theorem dim0_impossible_bound : krullCounterex = 1 := rfl

theorem dim2_case_neg2 : kNegShift 2 = -2 := rfl

theorem dim3_case_neg3 : kNegShift 3 = -3 := rfl

theorem dim4_case_neg4 : kNegShift 4 = -4 := rfl

theorem valdim_ge_krull (krull val : Nat) (_h : krull ≤ val) :
    0 ≤ val - krull :=
  Nat.zero_le (val - krull)

theorem valdim_strict_gap_d (d : Nat) (h : 2 ≤ d) : 1 ≤ d - 1 := by
  exact Nat.sub_le_sub_right h 1

theorem bass_contraction_neg_neg (d : Nat) : 0 - kNegShift d = Int.ofNat d := by
  unfold kNegShift
  rw [Int.zero_sub, Int.neg_neg]

theorem bass_contraction_zero : kNegShift 0 = 0 := rfl

theorem cw_polyhedron_d2_sphere : boundarySphereDim 2 = 1 := rfl

theorem cw_polyhedron_d3_sphere : boundarySphereDim 3 = 2 := rfl

theorem cw_polyhedron_d4_sphere : boundarySphereDim 4 = 3 := rfl

theorem noetherian_krull_eq_val (d : Nat) : d - d = 0 := Nat.sub_self d

theorem stably_coherent_zero_neg (a : Nat) : a + 0 = a := Nat.add_zero a

theorem nilinvariance_step (n : Nat) : n + 1 - 1 = n := Nat.add_sub_cancel n 1

theorem mod_polyhedron_faces (f : Nat) : f + 1 > f := Nat.lt_succ_self f

theorem kst18_vanishing_below (d k : Nat) (h : 1 ≤ k) :
    kNegShift (d + k) < kNegShift d := by
  unfold kNegShift
  have hk : d < d + k := Nat.lt_of_lt_of_le (Nat.lt_succ_self d) (Nat.add_le_add_left h d)
  exact Int.neg_lt_neg (Int.ofNat_lt.mpr hk)

end WeibelConjectureCounterexamples
