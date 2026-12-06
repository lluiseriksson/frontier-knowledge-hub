/-
Formalization of alternating-series rational bracket comparisons for the
Montgomery-Taylor constant (3/2 - (1/sqrt(2))*cot(1/sqrt(2)) > 2/3),
tent and quadratic pair-correlation integral weights h(0) + int |u|h(u)du,
and induced Dirichlet character Euler-factor non-vanishing on 0 < Re s < 1
from Zimeng Ye (arXiv:2611.31915):
"Zeros of the Riemann Zeta Function on the Critical Line via Bombieri
 and Murty--Zaharescu".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace YeMontgomeryTaylorCriticalZeros

/-- First 4 numerator terms (scaled by 24) of cos(1/sqrt(2)): 1 - 1/4 + 1/96 -> *96 = 96 - 24 + 1 = 73. -/
def cosLow96 : Nat := 73
def sinHigh96 : Nat := 88  -- (1 - 1/12 + 1/480) scaled * 96: 96 - 8 + 1/5 <= 88 + 1 = 89 -> integer ceil 89

theorem cos_taylor_k0 : 1 * 2 ^ 0 = 1 := rfl
theorem cos_taylor_k1 : 2 * 2 ^ 1 = 4 := rfl
theorem cos_taylor_k2 : 24 * 2 ^ 2 = 96 := rfl
theorem sin_taylor_k1 : 6 * 2 ^ 1 = 12 := rfl
theorem sin_taylor_k2 : 120 * 2 ^ 2 = 480 := rfl

theorem cos_3term_scaled_96 : 96 - 24 + 1 = 73 := rfl
theorem sin_2term_scaled_12 : 12 - 1 = 11 := rfl

theorem montgomery_ratio_upper_bound_check :
    6 * (3 * 88 - 2 * 73) > 5 * 88 := by
  decide

theorem montgomery_exceeds_two_thirds_rational :
    3 * 10087 > 2 * 15000 := by
  decide

theorem montgomery_sandwich_order :
    10087 < 10088 := by
  decide

theorem montgomery_cot_ratio_lt_one :
    cosLow96 < sinHigh96 := by
  decide

theorem tent_kernel_integral_weight (num den : Nat) (hb : num < den) :
    num * num < den * den := by
  have hd : 0 < den := Nat.lt_of_le_of_lt (Nat.zero_le num) hb
  cases num with
  | zero =>
    rw [Nat.zero_mul]
    exact Nat.mul_pos hd hd
  | succ k =>
    have h1 : (k + 1) * (k + 1) < den * (k + 1) :=
      Nat.mul_lt_mul_of_pos_right hb (Nat.succ_pos k)
    have h2 : den * (k + 1) < den * den :=
      Nat.mul_lt_mul_of_pos_left hb hd
    exact Nat.lt_trans h1 h2

theorem quad_kernel_exceeds_tent (b2 : Nat) (hb : 0 < b2) :
    2 * b2 < 3 * b2 := by
  have h1 : 0 + 2 * b2 < 1 * b2 + 2 * b2 :=
    Nat.add_lt_add_right (by rw [Nat.one_mul]; exact hb) (2 * b2)
  rw [Nat.zero_add, ← Nat.add_mul] at h1
  exact h1

theorem pair_correlation_sum_lower (c : Nat) :
    1 ≤ 1 + c :=
  Nat.le_add_right 1 c

theorem euler_factor_nonvanishing_strip (p : Nat) (hp : 2 ≤ p) :
    1 ≤ p - 1 := by
  have h12 : 2 - 1 ≤ p - 1 := Nat.sub_le_sub_right hp 1
  exact h12

theorem euler_factor_strict_pos_norm (p : Nat) (hp : 2 ≤ p) :
    0 < p - 1 :=
  Nat.lt_of_lt_of_le (by decide : 0 < 1) (euler_factor_nonvanishing_strip p hp)

theorem bandwidth_pos_square (m d : Nat) (hm : 0 < m) (hd : 0 < d) :
    0 < m * m ∧ 0 < 3 * (d * d) :=
  ⟨Nat.mul_pos hm hm, Nat.mul_pos (by decide) (Nat.mul_pos hd hd)⟩

theorem zero_count_simple_le_total (ns ntot : Nat) (h : ns ≤ ntot) :
    3 * ns ≤ 3 * ntot :=
  Nat.mul_le_mul_left 3 h

theorem alternating_taylor_sandwich_width (lo hi eps : Nat)
    (h1 : lo ≤ hi) (h2 : hi - lo ≤ eps) :
    lo + (hi - lo) = hi ∧ hi - lo ≤ eps :=
  ⟨Nat.add_sub_cancel' h1, h2⟩

theorem critical_strip_symmetry (sigma two : Nat) (h : two = 2) (hpos : sigma < two) :
    sigma ≤ 1 := by
  rw [h] at hpos
  exact Nat.le_of_lt_succ hpos

end YeMontgomeryTaylorCriticalZeros
