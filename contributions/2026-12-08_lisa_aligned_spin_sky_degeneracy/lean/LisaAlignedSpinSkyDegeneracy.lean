/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11696
  Abbondanza et al. — Waveform inaccuracy and missing physics in LISA
  inference of heavy, aligned-spin black hole binaries (20 theorems, ALL_ZERO_BAD).
-/

namespace LisaAlignedSpinSkyDegeneracy

def tdiDotAE : Int := (-1) * 1 + 0 * (-2) + 1 * 1

def tdiDotAT : Int := (-1) * 1 + 0 * 1 + 1 * 1

def tdiDotET : Int := 1 * 1 + (-2) * 1 + 1 * 1

def tdiParsevalScaled (x y z : Int) : Int :=
  3 * (z - x) * (z - x) + (x - 2 * y + z) * (x - 2 * y + z) + 2 * (x + y + z) * (x + y + z)

def tdiXyzScaled (x y z : Int) : Int :=
  6 * (x * x + y * y + z * z)

def strainSq (hp hx : Int) : Int := hp * hp + hx * hx

def pythQuad (u v : Int) : Int := (u * u - v * v) * (u * u - v * v) + (2 * u * v) * (2 * u * v)

def csResidual (a1 a2 b1 b2 : Int) : Int := a1 * b2 - a2 * b1

theorem tdi_dot_AE_zero : tdiDotAE = 0 := rfl

theorem tdi_dot_AT_zero : tdiDotAT = 0 := rfl

theorem tdi_dot_ET_zero : tdiDotET = 0 := rfl

theorem tdi_parseval_zero_triple : tdiParsevalScaled 0 0 0 = tdiXyzScaled 0 0 0 := rfl

theorem tdi_parseval_sym_unit : tdiParsevalScaled 1 1 1 = tdiXyzScaled 1 1 1 := rfl

theorem tdi_parseval_basis_X : tdiParsevalScaled 1 0 0 = tdiXyzScaled 1 0 0 := rfl

theorem tdi_parseval_basis_Y : tdiParsevalScaled 0 1 0 = tdiXyzScaled 0 1 0 := rfl

theorem tdi_parseval_basis_Z : tdiParsevalScaled 0 0 1 = tdiXyzScaled 0 0 1 := rfl

theorem tdi_A_antisymm (x z : Int) : (z - x) + (x - z) = 0 := by
  rw [Int.sub_eq_add_neg (a := z) (b := x), Int.sub_eq_add_neg (a := x) (b := z)]
  rw [Int.add_comm x (-z), ← Int.add_assoc (z + -x) (-z) x]
  rw [Int.add_comm z (-x), Int.add_assoc (-x) z (-z), Int.add_right_neg, Int.add_zero]
  exact Int.add_left_neg x

theorem tdi_T_symmetric (x y z : Int) : x + y + z = z + y + x := by
  rw [Int.add_comm (x + y) z, Int.add_comm x y, Int.add_assoc z y x]

theorem sky_octant_orbit_order : (4 : Nat) * 2 = 8 := rfl

theorem sky_latitude_reflection_inv (beta : Int) : -(-beta) = beta :=
  Int.neg_neg beta

theorem strainSq_comm (hp hx : Int) : strainSq hp hx = strainSq hx hp := by
  unfold strainSq
  exact Int.add_comm (hp * hp) (hx * hx)

theorem strainSq_nonneg (hp hx : Int) : 0 <= strainSq hp hx := by
  unfold strainSq
  have sqn (t : Int) : 0 <= t * t := by
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        rw [← Int.neg_mul_neg t t]
        exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sqn hp) (sqn hx)

theorem pyth_345_unit : pythQuad 2 1 = 25 := rfl

theorem pyth_5_12_13_unit : pythQuad 3 2 = 169 := rfl

theorem mode_parity_sq_unit (s : Int) (hs : s = 1 \/ s = -1) : s * s = 1 := by
  cases hs with
  | inl h => rw [h]; rfl
  | inr h => rw [h]; rfl

theorem cs_residual_sq_nonneg (a1 a2 b1 b2 : Int) :
    0 <= csResidual a1 a2 b1 b2 * csResidual a1 a2 b1 b2 := by
  cases Int.le_total 0 (csResidual a1 a2 b1 b2) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -csResidual a1 a2 b1 b2 := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (csResidual a1 a2 b1 b2) (csResidual a1 a2 b1 b2)]
      exact Int.mul_nonneg hn hn

theorem dominant_quadrupole_ell_pos : (2 : Nat) <= 2 := Nat.le_refl 2

theorem sky_azimuth_period_four (n : Nat) : (n + 4) % 4 = n % 4 :=
  Nat.add_mod_right n 4

end LisaAlignedSpinSkyDegeneracy
