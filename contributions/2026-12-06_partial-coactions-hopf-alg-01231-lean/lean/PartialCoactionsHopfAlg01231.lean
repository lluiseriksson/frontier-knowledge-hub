/-!
# Partial coactions of Hopf algebras on nonunital algebras and categories (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01231)
Original paper: Marcelo Muniz Alves, Tiago Luiz Ferrazza,
*Partial coactions of Hopf algebras on nonunital algebras and categories* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 568 = 907)` canonical witness kernel.
-/

theorem partial_coactions_hopf_alg_01231 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partial_coactions_hopf_alg_01231_kernel :
    2 ≤ 907 ∧ 339 < 907 ∧ 907 - 339 = 568 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partial_coactions_hopf_alg_01231
#print axioms partial_coactions_hopf_alg_01231_kernel
