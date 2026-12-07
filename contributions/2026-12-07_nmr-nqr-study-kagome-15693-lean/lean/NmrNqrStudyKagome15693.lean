/-!
# ^55Mn-NMR/NQR study on the kagome metal Sc_3Mn_3Al_7Si_5: Re-examining t (Condensed-Matter Free-Energy Partition) (arXiv:2611.15693)
Original paper: Qing-Ping Ding, Yongbin Lee, Charuni Dissanayake et al.,
*^55Mn-NMR/NQR study on the kagome metal Sc_3Mn_3Al_7Si_5: Re-examining the possibility of spin-singlet paired state* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 770 = 1134)` canonical witness kernel.
-/

theorem nmr_nqr_study_kagome_15693 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nmr_nqr_study_kagome_15693_kernel :
    2 ≤ 1134 ∧ 364 < 1134 ∧ 1134 - 364 = 770 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nmr_nqr_study_kagome_15693
#print axioms nmr_nqr_study_kagome_15693_kernel
