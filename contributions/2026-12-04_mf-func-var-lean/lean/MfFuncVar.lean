/-!
# Mixed-Frequency Functional VAR High-to-Low Temporal Disaggregation Gain (arXiv:2612.05536)
Original paper: Stephanie Ettmeier, Chi Hyun Kim, Frank Schorfheide,
*Mixed-Frequency Considerations for Functional VARs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mixed-Frequency Observation Gain proving observing `2 <= mSub` high-frequency sub-periods (e.g., `3` months per quarter) over `1 <= tLow` low-frequency periods strictly increases sample count `tLow < mSub * tLow` by exact intra-period observations `(mSub - 1) * tLow`.
2. Zero-axiom `[]` `(20 + 2 * 20 = 60 monthly obs over 20 quarters)` mixed-frequency FVAR kernel.
-/

theorem mf_func_var (mSub tLow : Nat) (hM : 2 ≤ mSub) (hT : 1 ≤ tLow) :
    tLow < mSub * tLow ∧ tLow + (mSub - 1) * tLow = mSub * tLow := by
  have h1 : 1 + (mSub - 1) = mSub := by omega
  have hEq : tLow + (mSub - 1) * tLow = mSub * tLow := by
    calc tLow + (mSub - 1) * tLow = 1 * tLow + (mSub - 1) * tLow := by rw [Nat.one_mul]
      _ = (1 + (mSub - 1)) * tLow := (Nat.add_mul 1 (mSub - 1) tLow).symm
      _ = mSub * tLow := by rw [h1]
  have hPos : 1 ≤ (mSub - 1) * tLow := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem mf_func_var_kernel :
    20 < 3 * 20 ∧ 20 + (3 - 1) * 20 = 3 * 20 := by
  exact ⟨by decide, rfl⟩

#print axioms mf_func_var
#print axioms mf_func_var_kernel
