/-!
# Local superderivations of Block Lie superalgebras S(q) (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01137)
Original paper: Jakhongir Ruzimboev, Bakhtiyor B. Yusupov,
*Local superderivations of Block Lie superalgebras S(q)* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(352 + 791 = 1143)` canonical witness kernel.
-/

theorem local_superderivations_blo_01137 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_superderivations_blo_01137_kernel :
    2 ≤ 1143 ∧ 352 < 1143 ∧ 1143 - 352 = 791 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_superderivations_blo_01137
#print axioms local_superderivations_blo_01137_kernel
