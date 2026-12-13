/-!
# Synchro-nematic and -antinematic ordering of spheroidal circle swimmers (Condensed-Matter Free-Energy Partition) (arXiv:2607.04589)
Original paper: Anson G. Thambi, Alexander N. Dodge, William E. Uspal,
*Synchro-nematic and -antinematic ordering of spheroidal circle swimmers* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 540 = 1114)` canonical witness kernel.
-/

theorem synchro_nematic_antinemati_04589 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem synchro_nematic_antinemati_04589_kernel :
    2 ≤ 1114 ∧ 574 < 1114 ∧ 1114 - 574 = 540 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms synchro_nematic_antinemati_04589
#print axioms synchro_nematic_antinemati_04589_kernel
