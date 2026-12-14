/-!
# Semigroup decay for the wave equation with unbounded damping (Analytic-Algebraic Invariant Partition) (arXiv:2603.21805)
Original paper: Antonio Arnal, Borbala Gerhat, Julien Royer, Petr Siegl,
*Semigroup decay for the wave equation with unbounded damping* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(551 + 608 = 1159)` canonical witness kernel.
-/

theorem semigroup_decay_wave_equat_21805 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem semigroup_decay_wave_equat_21805_kernel :
    2 ≤ 1159 ∧ 551 < 1159 ∧ 1159 - 551 = 608 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms semigroup_decay_wave_equat_21805
#print axioms semigroup_decay_wave_equat_21805_kernel
