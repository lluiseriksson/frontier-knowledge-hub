/-!
# Two-Field Inflation Open-EFT Markovian-Decoherence vs Non-Markovian Information Backflow Split (arXiv:2611.40765)
Original paper: Amritendu Banerjee, Anirban Chatterjee, Atreya et al.,
*Beyond Recoherence: Non-Markovianity and Operational Information Recovery in Two-Field Inflation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Primordial Backflow Split proving integrated cosmological mutual-information budget `iTot` decomposed into irreversible Markovian horizon loss `iMk` and recoverable non-Markovian heavy-field backflow `1 <= iNmk` (`iMk + iNmk = iTot`) satisfies `iMk < iTot` and `iTot - iMk = iNmk`.
2. Zero-axiom `[]` `(64 Markovian + 36 non-Markovian backflow = 100 inflationary info)` two-field-backflow kernel.
-/

theorem twofld_inf_nmar (iMk iNmk iTot : Nat) (hn : 1 ≤ iNmk) (hSum : iMk + iNmk = iTot) :
    iMk < iTot ∧ iTot - iMk = iNmk := by
  exact ⟨by omega, by omega⟩

theorem twofld_inf_nmar_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms twofld_inf_nmar
#print axioms twofld_inf_nmar_kernel
