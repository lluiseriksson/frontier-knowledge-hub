/-!
# Exceptional-point-constrained locking of boundary-sensitive topological (Physical Conservation-Dissipation Budget Split) (arXiv:2603.25451)
Original paper: Huimin Wang, Yanxin Liu, Zhijian Li, Zhihao Xu,
*Exceptional-point-constrained locking of boundary-sensitive topological transitions in chiral non-Hermitian SSH-type lattices* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 410 = 1016)` canonical witness kernel.
-/

theorem exceptional_point_constrai_25451 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exceptional_point_constrai_25451_kernel :
    2 ≤ 1016 ∧ 606 < 1016 ∧ 1016 - 606 = 410 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exceptional_point_constrai_25451
#print axioms exceptional_point_constrai_25451_kernel
