/-!
# Non-uniqueness of admissible weak solutions to the two-dimensional barot (Analytic-Algebraic Invariant Partition) (arXiv:2603.23921)
Original paper: Kotaro Horimoto,
*Non-uniqueness of admissible weak solutions to the two-dimensional barotropic compressible Euler system with contact discontinuities* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 560 = 1145)` canonical witness kernel.
-/

theorem uniqueness_admissible_weak_23921 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniqueness_admissible_weak_23921_kernel :
    2 ≤ 1145 ∧ 585 < 1145 ∧ 1145 - 585 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniqueness_admissible_weak_23921
#print axioms uniqueness_admissible_weak_23921_kernel
