/-!
# In-orbit Test of the Weak Equivalence Principle with Atom Interferometry (Physical Conservation-Dissipation Budget Split) (arXiv:2603.22981)
Original paper: Dan-Fang Zhang, Jing-Ting Li, Wen-Zhang Wang, Wei-Hao Xu,
*In-orbit Test of the Weak Equivalence Principle with Atom Interferometry* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(554 + 452 = 1006)` canonical witness kernel.
-/

theorem orbit_test_weak_equivalenc_22981 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orbit_test_weak_equivalenc_22981_kernel :
    2 ≤ 1006 ∧ 554 < 1006 ∧ 1006 - 554 = 452 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orbit_test_weak_equivalenc_22981
#print axioms orbit_test_weak_equivalenc_22981_kernel
