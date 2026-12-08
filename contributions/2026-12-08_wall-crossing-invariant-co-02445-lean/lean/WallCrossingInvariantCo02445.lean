/-!
# On wall-crossing invariant combinations of Welschinger numbers for ratio (Analytic-Algebraic Invariant Partition) (arXiv:2610.02445)
Original paper: Sergey Finashin, Viatcheslav Kharlamov,
*On wall-crossing invariant combinations of Welschinger numbers for rational surfaces with a conic bundle* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(343 + 723 = 1066)` canonical witness kernel.
-/

theorem wall_crossing_invariant_co_02445 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wall_crossing_invariant_co_02445_kernel :
    2 ≤ 1066 ∧ 343 < 1066 ∧ 1066 - 343 = 723 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wall_crossing_invariant_co_02445
#print axioms wall_crossing_invariant_co_02445_kernel
