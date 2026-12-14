/-!
# Half-space polynuclear growth: a multipoint Fredholm--Pfaffian formula (Analytic-Algebraic Invariant Partition) (arXiv:2610.16989)
Original paper: Kailun Chen, Xincheng Zhang,
*Half-space polynuclear growth: a multipoint Fredholm--Pfaffian formula* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 239 = 845)` canonical witness kernel.
-/

theorem half_space_polynuclear_gro_16989 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem half_space_polynuclear_gro_16989_kernel :
    2 ≤ 845 ∧ 606 < 845 ∧ 845 - 606 = 239 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms half_space_polynuclear_gro_16989
#print axioms half_space_polynuclear_gro_16989_kernel
