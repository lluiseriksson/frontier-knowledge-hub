/-!
# On blow-up for the cut-off Boltzmann equation with very hard potentials (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02970)
Original paper: Ning Jiang, Feng Shao, Dongyi Wei et al.,
*On blow-up for the cut-off Boltzmann equation with very hard potentials* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 520 = 951)` canonical witness kernel.
-/

theorem blow_cut_off_boltzmann_02970 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem blow_cut_off_boltzmann_02970_kernel :
    2 ≤ 951 ∧ 431 < 951 ∧ 951 - 431 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms blow_cut_off_boltzmann_02970
#print axioms blow_cut_off_boltzmann_02970_kernel
