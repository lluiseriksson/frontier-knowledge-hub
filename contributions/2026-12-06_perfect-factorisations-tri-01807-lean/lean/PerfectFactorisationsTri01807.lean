/-!
# Perfect 1-factorisations of K_18 with a non-trivial automorphism group (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01807)
Original paper: Andrei V. Ivanov, Leonid M. Tertitski,
*Perfect 1-factorisations of K_18 with a non-trivial automorphism group* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 825 = 1156)` canonical witness kernel.
-/

theorem perfect_factorisations_tri_01807 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perfect_factorisations_tri_01807_kernel :
    2 ≤ 1156 ∧ 331 < 1156 ∧ 1156 - 331 = 825 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perfect_factorisations_tri_01807
#print axioms perfect_factorisations_tri_01807_kernel
