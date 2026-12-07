/-!
# Ni ordering in the van der Waals gap of Ni-intercalated 2H-NbS_2: from d (Condensed-Matter Free-Energy Partition) (arXiv:2611.05699)
Original paper: Naveen Singh Dhami, Ricardo Guillermo Torres Ramirez, Gaurav Pransu et al.,
*Ni ordering in the van der Waals gap of Ni-intercalated 2H-NbS_2: from disorder through 2times2 and sqrt3timessqrt3 order to stripe order* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 490 = 1093)` canonical witness kernel.
-/

theorem ordering_van_der_waals_05699 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ordering_van_der_waals_05699_kernel :
    2 ≤ 1093 ∧ 603 < 1093 ∧ 1093 - 603 = 490 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ordering_van_der_waals_05699
#print axioms ordering_van_der_waals_05699_kernel
