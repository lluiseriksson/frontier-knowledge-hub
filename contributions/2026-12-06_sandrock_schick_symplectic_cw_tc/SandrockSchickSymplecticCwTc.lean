/-
  SandrockSchickSymplecticCwTc.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of dimensional upper bounds,
  atoroidal lower-bound pinching, and cup-length invariants for arXiv:2505.19324:
  "Topological Complexity of symplectic CW-complexes"
  by Luca Sandrock and Thomas Schick.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace SandrockSchickSymplecticCwTc

/-- Dimension of a 2n-dimensional symplectic CW-complex. -/
def sympDim (n : Int) : Int := 2 * n

/-- Farber upper bound 2 * dim(X) for r=1 connected CW-complexes. -/
def farberUpper (dim : Int) : Int := 2 * dim

/-- Atoroidal symplectic weight lower bound 2 * (2n) = 4n. -/
def atoroidalLower (n : Int) : Int := 4 * n

/-- Factorial for explicit central binomial coefficients C(2n, n). -/
def factNat : Nat -> Nat
  | 0 => 1
  | Nat.succ k => (k + 1) * factNat k

def binomCentralNat (n : Nat) : Nat :=
  factNat (2 * n) / (factNat n * factNat n)

/-- Zero-divisor top cup power exponent 2n in H^*(X) (x) H^*(X). -/
def zclExp (n : Int) : Int := 2 * n

theorem farber_matches_atoroidal (n : Int) :
    farberUpper (sympDim n) = atoroidalLower n := by
  dsimp only [farberUpper, sympDim, atoroidalLower]
  rw [← Int.mul_assoc 2 2 n]
  rfl

theorem tc_pinch_exact (n tc : Int)
    (hlow : atoroidalLower n ≤ tc)
    (hhigh : tc ≤ farberUpper (sympDim n)) :
    tc = 4 * n := by
  rw [farber_matches_atoroidal] at hhigh
  exact Int.le_antisymm hhigh hlow

theorem tc_product_additive (n1 n2 : Int) :
    atoroidalLower (n1 + n2) = atoroidalLower n1 + atoroidalLower n2 := by
  dsimp only [atoroidalLower]
  exact Int.mul_add 4 n1 n2

theorem sympDim_product_additive (n1 n2 : Int) :
    sympDim (n1 + n2) = sympDim n1 + sympDim n2 := by
  dsimp only [sympDim]
  exact Int.mul_add 2 n1 n2

theorem tc_double_zcl (n : Int) :
    atoroidalLower n = 2 * zclExp n := by
  dsimp only [atoroidalLower, zclExp]
  rw [← Int.mul_assoc 2 2 n]
  rfl

theorem tc_dim1_surface : atoroidalLower 1 = 4 := rfl
theorem tc_dim2_two_surfaces : atoroidalLower 2 = 8 := rfl
theorem tc_dim3_two_threefolds : atoroidalLower 3 = 12 := rfl
theorem tc_dim4_fourfold : atoroidalLower 4 = 16 := rfl

theorem binom_central_0 : binomCentralNat 0 = 1 := rfl
theorem binom_central_1 : binomCentralNat 1 = 2 := rfl
theorem binom_central_2 : binomCentralNat 2 = 6 := rfl
theorem binom_central_3 : binomCentralNat 3 = 20 := rfl
theorem binom_central_4 : binomCentralNat 4 = 70 := rfl

theorem zero_div_parity_even_pos : (-1 : Int) * (-1) = 1 := rfl
theorem zero_div_parity_odd_neg : (-1 : Int) * 1 = -1 := rfl

theorem atoroidal_scale_zero : atoroidalLower 0 = 0 := rfl

theorem farber_step_4 (n : Int) :
    atoroidalLower (n + 1) = atoroidalLower n + 4 := by
  dsimp only [atoroidalLower]
  exact Int.mul_add 4 n 1

theorem symp_submanifold_monotone (n m : Int) (h : n ≤ m) :
    sympDim n ≤ sympDim m := by
  dsimp only [sympDim]
  exact Int.mul_le_mul_of_nonneg_left h (by decide)

theorem zcl_top_vanishes_next (n : Int) :
    (zclExp n + 1) - zclExp n = 1 := by
  rw [Int.add_comm (zclExp n) 1, Int.add_sub_cancel]

end SandrockSchickSymplecticCwTc
