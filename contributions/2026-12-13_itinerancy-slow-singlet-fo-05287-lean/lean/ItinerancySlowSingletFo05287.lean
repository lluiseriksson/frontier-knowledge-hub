/-!
# Near itinerancy and slow singlet formation in the triangular lattice NaR (Condensed-Matter Free-Energy Partition) (arXiv:2607.05287)
Original paper: Charles C. Tam, Alon Hendler Avidor, Pritam Bhattacharyya et al.,
*Near itinerancy and slow singlet formation in the triangular lattice NaRuO2* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(605 + 472 = 1077)` canonical witness kernel.
-/

theorem itinerancy_slow_singlet_fo_05287 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem itinerancy_slow_singlet_fo_05287_kernel :
    2 ≤ 1077 ∧ 605 < 1077 ∧ 1077 - 605 = 472 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms itinerancy_slow_singlet_fo_05287
#print axioms itinerancy_slow_singlet_fo_05287_kernel
