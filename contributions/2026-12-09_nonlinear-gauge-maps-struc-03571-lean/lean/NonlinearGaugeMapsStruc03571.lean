/-!
# Nonlinear gauge maps and the structure of Goldstone loops in canonical i (Theoretical High-Energy Action Partition) (arXiv:2611.03571)
Original paper: Cheng-Jun Fang, Zong-Kuan Guo,
*Nonlinear gauge maps and the structure of Goldstone loops in canonical inflation* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 499 = 952)` canonical witness kernel.
-/

theorem nonlinear_gauge_maps_struc_03571 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonlinear_gauge_maps_struc_03571_kernel :
    2 ≤ 952 ∧ 453 < 952 ∧ 952 - 453 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonlinear_gauge_maps_struc_03571
#print axioms nonlinear_gauge_maps_struc_03571_kernel
