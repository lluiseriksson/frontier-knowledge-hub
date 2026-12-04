/-!
# JML Fongbe ASR Speech-Corpus Disjoint-Split Conservation Law (arXiv:2612.00019)
Original paper: Fréjus A. A. Laleye, Gaëlle P. Gangbe, Imane A. Adeoti, Izzoudine M. L. Yahaya, Fabroni B. Yoclounon, Jean-Eudes D. Awanvoeke,
*JML: A Large-Scale Fongbe Speech Corpus for ASR and Tonal Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dataset-split accounting proving disjoint train, validation, and test partitions summing to `nTot` bound every split (`nTr <= nTot ∧ nDev <= nTot ∧ nTe <= nTot`):
2. Zero-axiom `[]` `(8000, 1000, 1000, 10000)` JML-Fongbe kernel.
-/

theorem jml_fongbe_split_cons (nTr nDev nTe nTot : Nat) (h : nTr + nDev + nTe = nTot) :
    nTr ≤ nTot ∧ nDev ≤ nTot ∧ nTe ≤ nTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem jml_fongbe_kernel : 8000 + 1000 + 1000 = 10000 := by
  rfl

#print axioms jml_fongbe_split_cons
#print axioms jml_fongbe_kernel
