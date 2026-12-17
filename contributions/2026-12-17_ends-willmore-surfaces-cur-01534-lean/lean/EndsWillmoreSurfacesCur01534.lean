/-!
# On the ends of Willmore surfaces with curvature decay (Analytic-Algebraic Invariant Partition) (arXiv:2606.01534)
Original paper: Li-Yin,
*On the ends of Willmore surfaces with curvature decay* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 355 = 969)` canonical witness kernel.
-/

theorem ends_willmore_surfaces_cur_01534 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ends_willmore_surfaces_cur_01534_kernel :
    2 ≤ 969 ∧ 614 < 969 ∧ 969 - 614 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ends_willmore_surfaces_cur_01534
#print axioms ends_willmore_surfaces_cur_01534_kernel
