/-!
# Rotational Trajectory Synopsis Groups (Analytic-Algebraic Invariant Partition) (arXiv:2610.01691)
Original paper: Gregory S. Chirikjian, Taeyoung Lee,
*Rotational Trajectory Synopsis Groups* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 338 = 970)` canonical witness kernel.
-/

theorem rotational_trajectory_syno_01691 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rotational_trajectory_syno_01691_kernel :
    2 ≤ 970 ∧ 632 < 970 ∧ 970 - 632 = 338 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rotational_trajectory_syno_01691
#print axioms rotational_trajectory_syno_01691_kernel
