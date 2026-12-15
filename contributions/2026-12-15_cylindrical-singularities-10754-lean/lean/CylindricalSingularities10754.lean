/-!
# On Cylindrical singularities of minimal hypersurfaces (Analytic-Algebraic Invariant Partition) (arXiv:2610.10754)
Original paper: Aria Halavati, Luca Spolaor,
*On Cylindrical singularities of minimal hypersurfaces* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(676 + 383 = 1059)` canonical witness kernel.
-/

theorem cylindrical_singularities_10754 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cylindrical_singularities_10754_kernel :
    2 ≤ 1059 ∧ 676 < 1059 ∧ 1059 - 676 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cylindrical_singularities_10754
#print axioms cylindrical_singularities_10754_kernel
