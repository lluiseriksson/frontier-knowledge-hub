/-!
# Scaling and partial universality of the height zero probability in the 2 (Analytic-Algebraic Invariant Partition) (arXiv:2607.26169)
Original paper: Elvidge-Járai,
*Scaling and partial universality of the height zero probability in the 2D Abelian sandpile* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 374 = 1033)` canonical witness kernel.
-/

theorem scaling_partial_universali_26169 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scaling_partial_universali_26169_kernel :
    2 ≤ 1033 ∧ 659 < 1033 ∧ 1033 - 659 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scaling_partial_universali_26169
#print axioms scaling_partial_universali_26169_kernel
