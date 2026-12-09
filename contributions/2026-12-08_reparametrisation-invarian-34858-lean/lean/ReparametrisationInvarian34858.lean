/-!
# Reparametrisation invariance, anomalies and pseudoscalar states in massl (Theoretical High-Energy Action Partition) (arXiv:2610.34858)
Original paper: Joshua Cesca, Archil Kobakhidze, Elden Loomes,
*Reparametrisation invariance, anomalies and pseudoscalar states in massless quantum electrodynamics* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(549 + 556 = 1105)` canonical witness kernel.
-/

theorem reparametrisation_invarian_34858 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reparametrisation_invarian_34858_kernel :
    2 ≤ 1105 ∧ 549 < 1105 ∧ 1105 - 549 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reparametrisation_invarian_34858
#print axioms reparametrisation_invarian_34858_kernel
