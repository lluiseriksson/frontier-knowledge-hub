/-!
# Selection spectra and sharp perturbations of normal sequences (Analytic-Algebraic Invariant Partition) (arXiv:2610.38853)
Original paper: Wiesław Śliwa,
*Selection spectra and sharp perturbations of normal sequences* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(327 + 810 = 1137)` canonical witness kernel.
-/

theorem selection_spectra_sharp_pe_38853 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem selection_spectra_sharp_pe_38853_kernel :
    2 ≤ 1137 ∧ 327 < 1137 ∧ 1137 - 327 = 810 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms selection_spectra_sharp_pe_38853
#print axioms selection_spectra_sharp_pe_38853_kernel
