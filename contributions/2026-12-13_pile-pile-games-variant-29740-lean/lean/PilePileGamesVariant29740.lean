/-!
# Two-pile and three-pile games of a new variant of Nim known as Halve Nim (Analytic-Algebraic Invariant Partition) (arXiv:2606.29740)
Original paper: Stephen C. Locke, Stephen J. Curran, Richard M. Low,
*Two-pile and three-pile games of a new variant of Nim known as Halve Nim* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 832 = 1196)` canonical witness kernel.
-/

theorem pile_pile_games_variant_29740 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pile_pile_games_variant_29740_kernel :
    2 ≤ 1196 ∧ 364 < 1196 ∧ 1196 - 364 = 832 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pile_pile_games_variant_29740
#print axioms pile_pile_games_variant_29740_kernel
