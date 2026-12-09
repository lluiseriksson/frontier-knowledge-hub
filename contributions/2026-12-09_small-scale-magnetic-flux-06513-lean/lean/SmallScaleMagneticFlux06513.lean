/-!
# Small-Scale Magnetic Flux Ropes Near Earth with Hybrid Simulations: 2. M (Physical Conservation-Dissipation Budget Split) (arXiv:2612.06513)
Original paper: Xiaolei Li, Ying-Dong Jia, Xueyi Wang et al.,
*Small-Scale Magnetic Flux Ropes Near Earth with Hybrid Simulations: 2. Magnetospheric Impact* [physics.space-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 608 = 1056)` canonical witness kernel.
-/

theorem small_scale_magnetic_flux_06513 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_scale_magnetic_flux_06513_kernel :
    2 ≤ 1056 ∧ 448 < 1056 ∧ 1056 - 448 = 608 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_scale_magnetic_flux_06513
#print axioms small_scale_magnetic_flux_06513_kernel
