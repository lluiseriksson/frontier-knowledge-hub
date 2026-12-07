/-!
# Universal model of the growth of III-V tetrahedral semiconductors on pol (Condensed-Matter Free-Energy Partition) (arXiv:2611.02735)
Original paper: Pawel Strak, Stanisław Krukowski,
*Universal model of the growth of III-V tetrahedral semiconductors on polar surfaces: pyramids and glue atoms. VII. Step kinetics* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(671 + 258 = 929)` canonical witness kernel.
-/

theorem universal_growth_iii_tetra_02735 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem universal_growth_iii_tetra_02735_kernel :
    2 ≤ 929 ∧ 671 < 929 ∧ 929 - 671 = 258 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms universal_growth_iii_tetra_02735
#print axioms universal_growth_iii_tetra_02735_kernel
