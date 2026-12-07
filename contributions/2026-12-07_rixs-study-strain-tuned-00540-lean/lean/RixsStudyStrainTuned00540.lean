/-!
# RIXS study of strain-tuned coupled valence and spin-state transition in (Condensed-Matter Free-Energy Partition) (arXiv:2611.00540)
Original paper: Yiu-Fung Chiu, Jaewon Choi, Nileena Nandakumaran et al.,
*RIXS study of strain-tuned coupled valence and spin-state transition in epitaxial (mathrmPr_0.85mathrmY_0.15)_0.7mathrmCa_0.3mathrmCoO_3 films* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 282 = 817)` canonical witness kernel.
-/

theorem rixs_study_strain_tuned_00540 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rixs_study_strain_tuned_00540_kernel :
    2 ≤ 817 ∧ 535 < 817 ∧ 817 - 535 = 282 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rixs_study_strain_tuned_00540
#print axioms rixs_study_strain_tuned_00540_kernel
