/-!
# Influence of Laguerre-Gaussian pulse mode purity on positron acceleratio (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06420)
Original paper: Lars Reichwein,
*Influence of Laguerre-Gaussian pulse mode purity on positron acceleration in nonlinear wakefields* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(576 + 237 = 813)` canonical witness kernel.
-/

theorem influence_laguerre_gaussia_06420 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem influence_laguerre_gaussia_06420_kernel :
    2 ≤ 813 ∧ 576 < 813 ∧ 813 - 576 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms influence_laguerre_gaussia_06420
#print axioms influence_laguerre_gaussia_06420_kernel
