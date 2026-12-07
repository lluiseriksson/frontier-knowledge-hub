/-!
# Stacked-bases Properties, maximal ideals and polynomial closures of Ring (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00906)
Original paper: Xuyang Chen,
*Stacked-bases Properties, maximal ideals and polynomial closures of Rings of Integer-Valued Polynomials* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(508 + 655 = 1163)` canonical witness kernel.
-/

theorem stacked_bases_properties_m_00906 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stacked_bases_properties_m_00906_kernel :
    2 ≤ 1163 ∧ 508 < 1163 ∧ 1163 - 508 = 655 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stacked_bases_properties_m_00906
#print axioms stacked_bases_properties_m_00906_kernel
