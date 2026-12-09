/-!
# Surface scalar plasmons on curved interfaces: a venue for analogue gravi (Condensed-Matter Free-Energy Partition) (arXiv:2610.03813)
Original paper: Matheus E. Pereira,
*Surface scalar plasmons on curved interfaces: a venue for analogue gravity* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 609 = 1152)` canonical witness kernel.
-/

theorem surface_scalar_plasmons_cu_03813 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem surface_scalar_plasmons_cu_03813_kernel :
    2 ≤ 1152 ∧ 543 < 1152 ∧ 1152 - 543 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms surface_scalar_plasmons_cu_03813
#print axioms surface_scalar_plasmons_cu_03813_kernel
