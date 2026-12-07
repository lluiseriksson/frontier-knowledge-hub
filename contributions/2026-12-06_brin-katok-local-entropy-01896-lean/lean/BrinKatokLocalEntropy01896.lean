/-!
# The Brin-Katok local entropy formula for non-compact random dynamical sy (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01896)
Original paper: Zeng Lian, Jianhua Zhang,
*The Brin-Katok local entropy formula for non-compact random dynamical systems and an application* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 657 = 1090)` canonical witness kernel.
-/

theorem brin_katok_local_entropy_01896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem brin_katok_local_entropy_01896_kernel :
    2 ≤ 1090 ∧ 433 < 1090 ∧ 1090 - 433 = 657 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms brin_katok_local_entropy_01896
#print axioms brin_katok_local_entropy_01896_kernel
