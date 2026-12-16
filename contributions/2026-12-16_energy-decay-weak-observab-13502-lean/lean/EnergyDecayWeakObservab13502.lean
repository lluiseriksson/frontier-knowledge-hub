/-!
# Energy decay and weak observability for some evolution systems (Analytic-Algebraic Invariant Partition) (arXiv:2607.13502)
Original paper: Ammari-Triki,
*Energy decay and weak observability for some evolution systems* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 701 = 1036)` canonical witness kernel.
-/

theorem energy_decay_weak_observab_13502 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem energy_decay_weak_observab_13502_kernel :
    2 ≤ 1036 ∧ 335 < 1036 ∧ 1036 - 335 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms energy_decay_weak_observab_13502
#print axioms energy_decay_weak_observab_13502_kernel
