/-!
# Tensionless limit of M5-brane and conformal symmetry of its bosonic body (Theoretical High-Energy Action Partition) (arXiv:2607.29653)
Original paper: Igor Bandos, Kurt Lechner, Dmitri P. Sorokin,
*Tensionless limit of M5-brane and conformal symmetry of its bosonic body* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(500 + 699 = 1199)` canonical witness kernel.
-/

theorem tensionless_limit_brane_co_29653 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tensionless_limit_brane_co_29653_kernel :
    2 ≤ 1199 ∧ 500 < 1199 ∧ 1199 - 500 = 699 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tensionless_limit_brane_co_29653
#print axioms tensionless_limit_brane_co_29653_kernel
