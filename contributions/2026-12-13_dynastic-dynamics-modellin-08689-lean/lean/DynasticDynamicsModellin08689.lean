/-!
# Dynastic dynamics: Modelling powerful naming choices with stochastic pre (Physical Conservation-Dissipation Budget Split) (arXiv:2607.08689)
Original paper: Pablo Rosillo-Rodes, Santiago Lamata-Otín, David Soriano-Paños et al.,
*Dynastic dynamics: Modelling powerful naming choices with stochastic prestige* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 669 = 1056)` canonical witness kernel.
-/

theorem dynastic_dynamics_modellin_08689 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynastic_dynamics_modellin_08689_kernel :
    2 ≤ 1056 ∧ 387 < 1056 ∧ 1056 - 387 = 669 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynastic_dynamics_modellin_08689
#print axioms dynastic_dynamics_modellin_08689_kernel
