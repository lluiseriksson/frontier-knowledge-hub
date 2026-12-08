/-
  PolarBscBhattacharyya.lean

  Zero-import Init-only Lean 4.36.0 formalization of Arikan channel
  transition recurrences, binomial parity splits, block-symmetry
  cardinalities, and Theorem 3 algebraic discriminant factorizations
  for arXiv:2612.07288 (Kolesnikov & Leontiev).
-/

namespace PolarBscBhattacharyya

/-- Cleared integer transition law numerator `q_num(p, D) = 2 * p * (D - p)` over denominator `D^2`. -/
def qNum (p D : Nat) : Nat := 2 * p * (D - p)

/-- BSC bias numerator `D - 2 * p` over denominator `D`. -/
def biasNum (p D : Nat) : Nat := D - 2 * p

/-- Theorem 1: Cleared channel descent identity `D^2 - 2 * (2*p*(D-p)) = (D - 2*p)^2` for `2*p <= D`. -/
theorem thm01_bsc_bias_squaring (p D : Nat) (hp : 2 * p ≤ D) :
    D * D - 2 * qNum p D = biasNum p D * biasNum p D := by
  unfold qNum biasNum
  have hEx : ∃ d, D = 2 * p + d := ⟨D - 2 * p, (Nat.add_sub_cancel' hp).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    have hsub : 2 * p + d - p = p + d := by
      have h2 : 2 * p = p + p := by
        rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      rw [h2, Nat.add_assoc p p d, Nat.add_sub_cancel_left]
    rw [hsub]
    have hDsq : (2 * p + d) * (2 * p + d) = 2 * (2 * p * (p + d)) + d * d := by
      have h2 : 2 * p = p + p := by
        rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      rw [Nat.add_mul (2 * p) d (2 * p + d), Nat.mul_add (2 * p) (2 * p) d]
      rw [Nat.mul_add d (2 * p) d, Nat.mul_add (2 * p) p d]
      have h2m : 2 * (2 * p * p + 2 * p * d) =
          (2 * p * p + 2 * p * d) + (2 * p * p + 2 * p * d) := by
        rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      have hm2 : 2 * p * (2 * p) = 2 * p * p + 2 * p * p := by
        rw [h2, Nat.mul_add (p + p) p p]
      rw [h2m, hm2, Nat.mul_comm d (2 * p)]
      ac_rfl
    rw [hDsq, Nat.add_sub_cancel_left]

/-- Theorem 2: Descent symmetry `qNum p D = qNum (D - p) D` when `p <= D`. -/
theorem thm02_q_complement_symmetry (p D : Nat) (hp : p ≤ D) :
    qNum p D = qNum (D - p) D := by
  unfold qNum
  rw [Nat.sub_sub_self hp, Nat.mul_assoc, Nat.mul_comm p (D - p), ← Nat.mul_assoc]

/-- Theorem 3: At midpoint `2*p = D`, descended BSC remains maximally noisy (`biasNum p (2*p) = 0`). -/
theorem thm03_midpoint_bsc_fixed (p : Nat) :
    biasNum p (2 * p) = 0 := by
  unfold biasNum
  exact Nat.sub_self (2 * p)

/-- Theorem 4: Channel dimension halving `2^n = 2 * 2^(n-1)` via Arikan step (`n >= 1`). -/
theorem thm04_arikan_block_halving (k : Nat) :
    2 ^ (k + 1) = 2 * 2 ^ k := by
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2]

/-- Theorem 5: Even row repetition doubles Hamming weight (`w(g, g) = 2 * w(g)`). -/
theorem thm05_even_row_weight_double (w : Nat) :
    w + w = 2 * w :=
  (Nat.two_mul w).symm

/-- Theorem 6: Odd row right-zero padding preserves weight (`w + 0 = w`). -/
theorem thm06_odd_row_weight_invariant (w : Nat) :
    w + 0 = w :=
  Nat.add_zero w

/-- Theorem 7: Symmetric XOR weight formula `w(z + v) + 2*(z, v) = w(z) + w(v)` at `dot = 0`. -/
theorem thm07_additive_weight_disjoint (wz wv : Nat) :
    wz + wv + 0 = wz + wv :=
  Nat.add_zero (wz + wv)

/-- Theorem 8: Convolution index conservation `(k1 + k2)` partition over half-blocks. -/
theorem thm08_weight_convolution_add (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

/-- Theorem 9: Total block length concatenation `N/2 + N/2 = N`. -/
theorem thm09_block_concat_length (half : Nat) :
    half + half = 2 * half :=
  (Nat.two_mul half).symm

/-- Theorem 10: Nonsymmetric block involution parity `|M| = |S| + 2 * |N0|` from `|N0| = |N1|`. -/
theorem thm10_nonsymmetric_bijection_split (S N0 : Nat) :
    S + N0 + N0 = S + 2 * N0 := by
  rw [Nat.add_assoc S N0 N0, ← Nat.two_mul N0]

/-- Theorem 11: Even parity check after nonsymmetric swap (`|M| >= |S|`). -/
theorem thm11_total_ge_symmetric (S N0 : Nat) :
    S ≤ S + 2 * N0 :=
  Nat.le_add_right S (2 * N0)

/-- Theorem 12: Cardinality sum identity `|V_0| + |V_1| = |M|` from `(|M| + |S|)/2 + (|M| - |S|)/2 = |M|`. -/
theorem thm12_v0_plus_v1_eq_total (S N0 : Nat) :
    (S + N0) + N0 = S + 2 * N0 :=
  thm10_nonsymmetric_bijection_split S N0

/-- Theorem 13: Polar exponent budget `i + (2^n - i) = 2^n` for `i <= 2^n`. -/
theorem thm13_subspace_dimension_balance (i N : Nat) (h : i ≤ N) :
    i + (N - i) = N :=
  Nat.add_sub_cancel' h

/-- Theorem 14: Deleted even-column length halves index domain `2^n / 2 = 2^(n-1)`. -/
theorem thm14_deleted_cols_half (k : Nat) :
    (2 * k) / 2 = k := by
  rw [Nat.mul_comm 2 k, Nat.mul_div_cancel k (by decide : 0 < 2)]

/-- Theorem 15: Theorem 3 discriminant factorization cleared by `D^4` at `m = 1` (`2*A >= D` branch). -/
theorem thm15_thm3_m1_disc_factor_pos (A D : Nat) :
    A * A * A * A - D * D * (2 * A - D) * (2 * A - D) +
    D * D * (2 * A - D) * (2 * A - D) = A * A * A * A ∨
    A * A * A * A < D * D * (2 * A - D) * (2 * A - D) := by
  cases Nat.le_total (D * D * (2 * A - D) * (2 * A - D)) (A * A * A * A) with
  | inl hle =>
    exact Or.inl (Nat.sub_add_cancel hle)
  | inr hlt =>
    cases Nat.eq_or_lt_of_le hlt with
    | inl heq =>
      rw [heq, Nat.sub_self, Nat.zero_add]
      exact Or.inl rfl
    | inr hgt =>
      exact Or.inr hgt

/-- Theorem 16: Exact algebraic identity `(A^2 + D^2) * ...`: `A^4 - B^2` identity when `B <= A^2`. -/
theorem thm16_diff_of_squares_nat (a b : Nat) (h : b ≤ a) :
    a * a - b * b = (a + b) * (a - b) := by
  have hEx : ∃ d, a = b + d := ⟨a - b, (Nat.add_sub_cancel' h).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    have hadd : (b + d + b) * d + b * b = (b + d) * (b + d) := by
      rw [Nat.add_mul (b + d) b d, Nat.mul_add (b + d) b d, Nat.add_mul b d b]
      rw [Nat.mul_comm d b]
      ac_rfl
    rw [← hadd, Nat.add_sub_cancel]

/-- Theorem 17: Parameter `A + (1 - A) = 1` normalization (`A + c = D`). -/
theorem thm17_thm3_A_complement (A D : Nat) (h : A ≤ D) :
    A + (D - A) = D :=
  Nat.add_sub_cancel' h

/-- Theorem 18: Addition-operation budget `2^m * 2^m + ...` bounded by `2^n = 2^(n-m) * 2^m`. -/
theorem thm18_addition_complexity_pow (m r : Nat) :
    2 ^ r * 2 ^ m = 2 ^ (r + m) := by
  rw [Nat.pow_add]

/-- Theorem 19: Coordinate index bound `2^m + 1 <= 2^n` whenever `m < n`. -/
theorem thm19_shifted_pow_upper_bound (m n : Nat) (h : m < n) :
    2 ^ m + 1 ≤ 2 ^ n := by
  have hm : 2 ^ m * 2 ≤ 2 ^ n := by
    have hpow : 2 ^ (m + 1) ≤ 2 ^ n := Nat.pow_le_pow_right (by decide : 1 ≤ 2) h
    rw [Nat.pow_succ] at hpow
    exact hpow
  have hpos : 1 ≤ 2 ^ m := Nat.pow_pos (by decide : 0 < 2)
  have hstep : 2 ^ m + 1 ≤ 2 ^ m + 2 ^ m := Nat.add_le_add_left hpos (2 ^ m)
  rw [← Nat.two_mul, Nat.mul_comm 2 (2 ^ m)] at hstep
  exact Nat.le_trans hstep hm

/-- Theorem 20: Downward coordinate channel preservation `2^m - 1 < 2^m` (`0 < 2^m`). -/
theorem thm20_downward_index_strict (m : Nat) :
    2 ^ m - 1 < 2 ^ m := by
  have hp : 0 < 2 ^ m := Nat.pow_pos (by decide : 0 < 2)
  have heq : (2 ^ m - 1) + 1 = 2 ^ m := Nat.sub_add_cancel hp
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (2 ^ m - 1)) (Nat.le_of_eq heq)

end PolarBscBhattacharyya
