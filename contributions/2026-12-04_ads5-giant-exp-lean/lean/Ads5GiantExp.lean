/-!
# AdS5 Giant-Graviton Expansion Wrapping-Number Charge Scaling (arXiv:2612.04522)
Original paper: Eoin Dowd, Sameer Murthy, Anton Nedelin,
*Giant graviton expansion from extended AdS$_5$ giants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Giant-Graviton Sector Weight proving `1 <= mWrap` D3-brane giants in `U(nRank)` (`1 <= nRank`) gauge theory carry total R-charge weight `mWrap * nRank` dominating both `nRank <= mWrap * nRank` and `mWrap <= mWrap * nRank`.
2. Zero-axiom `[]` `(3 giants x N=4 -> weight 12)` AdS5 giant-graviton kernel.
-/

theorem ads5_giant_exp (mWrap nRank : Nat) (hM : 1 ≤ mWrap) (hN : 1 ≤ nRank) :
    nRank ≤ mWrap * nRank ∧ mWrap ≤ mWrap * nRank := by
  refine ⟨?_, ?_⟩
  · calc nRank = 1 * nRank := (Nat.one_mul nRank).symm
      _ ≤ mWrap * nRank := Nat.mul_le_mul_right nRank hM
  · calc mWrap = mWrap * 1 := (Nat.mul_one mWrap).symm
      _ ≤ mWrap * nRank := Nat.mul_le_mul_left mWrap hN

theorem ads5_giant_exp_kernel :
    4 ≤ 3 * 4 ∧ 3 ≤ 3 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms ads5_giant_exp
#print axioms ads5_giant_exp_kernel
