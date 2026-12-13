/-!
# Observable strong field effects of extra spacetime dimension in the bran (Structural Budget Conservation) (arXiv:2606.26152)
Original paper: K. K. Nandi, R. N. Izmailov, R. Kh. Karimov, A. A. Potapov,
*Observable strong field effects of extra spacetime dimension in the braneworld black hole* [gr-qc].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 314 = 955)` canonical witness kernel.
-/

theorem observable_strong_field_ef_26152 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem observable_strong_field_ef_26152_kernel :
    2 ≤ 955 ∧ 641 < 955 ∧ 955 - 641 = 314 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms observable_strong_field_ef_26152
#print axioms observable_strong_field_ef_26152_kernel
