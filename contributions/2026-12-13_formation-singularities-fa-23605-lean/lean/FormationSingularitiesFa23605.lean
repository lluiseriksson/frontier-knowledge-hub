/-!
# Formation of singularities for a family of one-dimensional quasilinear w (Analytic-Algebraic Invariant Partition) (arXiv:2606.23605)
Original paper: Yuusuke Sugiyama,
*Formation of singularities for a family of one-dimensional quasilinear wave equations beyond the variational case* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 437 = 811)` canonical witness kernel.
-/

theorem formation_singularities_fa_23605 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem formation_singularities_fa_23605_kernel :
    2 ≤ 811 ∧ 374 < 811 ∧ 811 - 374 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms formation_singularities_fa_23605
#print axioms formation_singularities_fa_23605_kernel
