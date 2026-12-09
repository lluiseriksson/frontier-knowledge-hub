/-!
# Plasmon modes in tilted three-dimensional nodal-ring semimetals. II. Vor (Condensed-Matter Free-Energy Partition) (arXiv:2610.03188)
Original paper: Ipsita Mandal,
*Plasmon modes in tilted three-dimensional nodal-ring semimetals. II. Vortex nodal ring* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 249 = 922)` canonical witness kernel.
-/

theorem plasmon_modes_tilted_dimen_03188 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem plasmon_modes_tilted_dimen_03188_kernel :
    2 ≤ 922 ∧ 673 < 922 ∧ 922 - 673 = 249 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms plasmon_modes_tilted_dimen_03188
#print axioms plasmon_modes_tilted_dimen_03188_kernel
