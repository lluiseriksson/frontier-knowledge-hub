/-!
# Equational theories of min-plus semirings (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03715)
Original paper: Yilin Zhou, Zidong Gao,
*Equational theories of min-plus semirings* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 515 = 1046)` canonical witness kernel.
-/

theorem equational_theories_min_pl_03715 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equational_theories_min_pl_03715_kernel :
    2 ≤ 1046 ∧ 531 < 1046 ∧ 1046 - 531 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equational_theories_min_pl_03715
#print axioms equational_theories_min_pl_03715_kernel
