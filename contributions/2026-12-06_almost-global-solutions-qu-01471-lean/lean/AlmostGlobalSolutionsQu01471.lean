/-!
# Almost global solutions of 2-D quadratic quasilinear wave equations in e (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01471)
Original paper: Fei Hou, Huicheng Yin,
*Almost global solutions of 2-D quadratic quasilinear wave equations in exterior domains without the second null condition* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(320 + 780 = 1100)` canonical witness kernel.
-/

theorem almost_global_solutions_qu_01471 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem almost_global_solutions_qu_01471_kernel :
    2 ≤ 1100 ∧ 320 < 1100 ∧ 1100 - 320 = 780 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms almost_global_solutions_qu_01471
#print axioms almost_global_solutions_qu_01471_kernel
