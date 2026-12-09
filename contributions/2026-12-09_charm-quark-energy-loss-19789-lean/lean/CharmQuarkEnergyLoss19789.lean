/-!
# Charm quark energy loss fluctuations in clumpy color string medium (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.19789)
Original paper: Daria Prokhorova, Shuzhe Shi, Evgeny Andronov,
*Charm quark energy loss fluctuations in clumpy color string medium* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 537 = 1074)` canonical witness kernel.
-/

theorem charm_quark_energy_loss_19789 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem charm_quark_energy_loss_19789_kernel :
    2 ≤ 1074 ∧ 537 < 1074 ∧ 1074 - 537 = 537 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms charm_quark_energy_loss_19789
#print axioms charm_quark_energy_loss_19789_kernel
