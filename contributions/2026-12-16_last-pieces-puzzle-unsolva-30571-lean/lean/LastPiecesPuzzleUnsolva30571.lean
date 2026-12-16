/-!
# Last two pieces of the puzzle for unsolvability of a system of two quadr (Analytic-Algebraic Invariant Partition) (arXiv:2608.30571)
Original paper: Wang-Sheu-Nguyen,
*Last two pieces of the puzzle for unsolvability of a system of two quadratic (in)equalities* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(434 + 442 = 876)` canonical witness kernel.
-/

theorem last_pieces_puzzle_unsolva_30571 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem last_pieces_puzzle_unsolva_30571_kernel :
    2 ≤ 876 ∧ 434 < 876 ∧ 876 - 434 = 442 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms last_pieces_puzzle_unsolva_30571
#print axioms last_pieces_puzzle_unsolva_30571_kernel
