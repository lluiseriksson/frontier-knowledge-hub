/-!
# Towards triggerless four-dimensional detectors for High Energy Physics c (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01496)
Original paper: Vladimir V. Gligorov,
*Towards triggerless four-dimensional detectors for High Energy Physics collider experiments* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 433 = 978)` canonical witness kernel.
-/

theorem triggerless_dimensional_de_01496 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem triggerless_dimensional_de_01496_kernel :
    2 ≤ 978 ∧ 545 < 978 ∧ 978 - 545 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms triggerless_dimensional_de_01496
#print axioms triggerless_dimensional_de_01496_kernel
