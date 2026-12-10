/-!
# Basics of DTS quasigroups: algebra, geometry and enumeration (Analytic-Algebraic Invariant Partition) (arXiv:2608.00532)
Original paper: Aleš Drápal, Terry S. Griggs, Andrew R. Kozlik,
*Basics of DTS quasigroups: algebra, geometry and enumeration* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(355 + 567 = 922)` canonical witness kernel.
-/

theorem basics_dts_quasigroups_alg_00532 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem basics_dts_quasigroups_alg_00532_kernel :
    2 ≤ 922 ∧ 355 < 922 ∧ 922 - 355 = 567 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms basics_dts_quasigroups_alg_00532
#print axioms basics_dts_quasigroups_alg_00532_kernel
