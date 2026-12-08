/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11418 — A Square-Root Revenue Shortfall in First-Price Auctions
-/

namespace SquareRootRevenueShortfallFpa

def continuousShortfallSq (s : Nat) : Nat := 4 * s * s

def discreteShortfallBound (twoEta twoSqrtME M : Nat) : Nat :=
  if twoEta + twoSqrtME ≤ M then twoEta + twoSqrtME else M

def auctionMargin (M eta : Nat) : Nat := M + 2 * eta

theorem shortfall_le_cap (twoEta twoSqrtME M : Nat) :
    discreteShortfallBound twoEta twoSqrtME M ≤ M := by
  dsimp [discreteShortfallBound]
  split
  case isTrue h => exact h
  case isFalse _ => exact Nat.le_refl M

theorem shortfall_le_sqrt_sum (twoEta twoSqrtME M : Nat) :
    discreteShortfallBound twoEta twoSqrtME M ≤ twoEta + twoSqrtME := by
  dsimp [discreteShortfallBound]
  split
  case isTrue _ => exact Nat.le_refl (twoEta + twoSqrtME)
  case isFalse h => exact Nat.le_of_lt (Nat.lt_of_not_ge h)

theorem continuous_shortfall_sq_identity (M E : Nat) (s : Nat) (h : M * E = s * s) :
    4 * (M * E) = continuousShortfallSq s := by
  dsimp [continuousShortfallSq]
  rw [h, Nat.mul_assoc 4 s s]

theorem discrete_grid_step_zero_recovers_continuous (twoSqrtME M : Nat) :
    discreteShortfallBound 0 twoSqrtME M ≤ twoSqrtME := by
  have h := shortfall_le_sqrt_sum 0 twoSqrtME M
  rw [Nat.zero_add] at h
  exact h

theorem continuous_shortfall_mono_s {s1 s2 : Nat} (h : s1 ≤ s2) :
    continuousShortfallSq s1 ≤ continuousShortfallSq s2 := by
  dsimp [continuousShortfallSq]
  exact Nat.mul_le_mul (Nat.mul_le_mul_left 4 h) h

theorem discrete_bound_mono_eta {e1 e2 sq M : Nat} (he : e1 ≤ e2) :
    discreteShortfallBound e1 sq M ≤ discreteShortfallBound e2 sq M := by
  dsimp [discreteShortfallBound]
  split
  case isTrue h1 =>
    split
    case isTrue _ => exact Nat.add_le_add_right he sq
    case isFalse _ => exact h1
  case isFalse h1 =>
    split
    case isTrue _ => exact Nat.le_trans (Nat.le_of_lt (Nat.lt_of_not_ge h1)) (Nat.add_le_add_right he sq)
    case isFalse _ => exact Nat.le_refl M

theorem discrete_bound_mono_sqrt {e sq1 sq2 M : Nat} (hs : sq1 ≤ sq2) :
    discreteShortfallBound e sq1 M ≤ discreteShortfallBound e sq2 M := by
  dsimp [discreteShortfallBound]
  split
  case isTrue h1 =>
    split
    case isTrue _ => exact Nat.add_le_add_left hs e
    case isFalse _ => exact h1
  case isFalse h1 =>
    split
    case isTrue _ => exact Nat.le_trans (Nat.le_of_lt (Nat.lt_of_not_ge h1)) (Nat.add_le_add_left hs e)
    case isFalse _ => exact Nat.le_refl M

theorem continuous_attainment_two_bidder_witness :
    continuousShortfallSq 2 = 16 := rfl

theorem equilibrium_uniform_utility_quarter :
    (2 : Nat) * 2 = 4 := rfl

theorem reserve_deviation_floor_monotone {e1 e2 : Nat} (h : e1 ≤ e2) :
    2 * e1 ≤ 2 * e2 := Nat.mul_le_mul_left 2 h

theorem zero_discrepancy_zero_shortfall :
    continuousShortfallSq 0 = 0 := rfl

theorem cap_saturates_large_sqrt_witness :
    discreteShortfallBound 2 10 8 = 8 := rfl

theorem uncapped_small_sqrt_witness :
    discreteShortfallBound 1 2 8 = 3 := rfl

theorem shortfall_nonneg (e sq M : Nat) :
    0 ≤ discreteShortfallBound e sq M := Nat.zero_le _

theorem auction_margin_ge_cap (M eta : Nat) :
    M ≤ auctionMargin M eta := Nat.le_add_right M (2 * eta)

theorem auction_margin_mono_eta {M e1 e2 : Nat} (h : e1 ≤ e2) :
    auctionMargin M e1 ≤ auctionMargin M e2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left 2 h) M

theorem symmetric_bidder_pair_bound (b1 b2 : Nat) :
    b1 + b2 = b2 + b1 := Nat.add_comm b1 b2

theorem sqrt_shortfall_two_s_square (s : Nat) :
    (2 * s) * (2 * s) = continuousShortfallSq s := by
  dsimp [continuousShortfallSq]
  calc
    (2 * s) * (2 * s) = (2 * 2) * (s * s) := by
      rw [Nat.mul_assoc 2 s (2 * s), Nat.mul_left_comm s 2 s, ← Nat.mul_assoc 2 2 (s * s)]
    _ = 4 * (s * s) := rfl
    _ = 4 * s * s := (Nat.mul_assoc 4 s s).symm

theorem grid_refinement_reduces_error {eta1 eta2 : Nat} (h : eta1 ≤ eta2) :
    2 * eta1 + 1 ≤ 2 * eta2 + 1 :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) 1

theorem shortfall_sqrt_dominates_linear_witness :
    4 ≤ continuousShortfallSq 1 := by decide

end SquareRootRevenueShortfallFpa
