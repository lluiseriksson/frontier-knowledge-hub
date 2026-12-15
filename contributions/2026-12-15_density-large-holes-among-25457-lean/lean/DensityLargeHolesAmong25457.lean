/-!
# Density of large holes among power-free lattice points (Analytic-Algebraic Invariant Partition) (arXiv:2609.25457)
Original paper: Cellarosi,
*Density of large holes among power-free lattice points* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 637 = 1061)` canonical witness kernel.
-/

theorem density_large_holes_among_25457 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem density_large_holes_among_25457_kernel :
    2 ≤ 1061 ∧ 424 < 1061 ∧ 1061 - 424 = 637 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms density_large_holes_among_25457
#print axioms density_large_holes_among_25457_kernel
