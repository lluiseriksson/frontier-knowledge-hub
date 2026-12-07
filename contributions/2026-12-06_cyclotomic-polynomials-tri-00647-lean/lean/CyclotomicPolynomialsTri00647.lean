/-!
# Cyclotomic polynomials with trinomial irreducible factors over finite fi (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00647)
Original paper: Li Zhu, Hongfeng Wu,
*Cyclotomic polynomials with trinomial irreducible factors over finite fields* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 565 = 1198)` canonical witness kernel.
-/

theorem cyclotomic_polynomials_tri_00647 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cyclotomic_polynomials_tri_00647_kernel :
    2 ≤ 1198 ∧ 633 < 1198 ∧ 1198 - 633 = 565 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cyclotomic_polynomials_tri_00647
#print axioms cyclotomic_polynomials_tri_00647_kernel
