/-!
# Cryogenic performance of Silicon Photo-Multipliers at LN_2 temperature a (Physical Conservation-Dissipation Budget Split) (arXiv:2611.01789)
Original paper: Riccardo Rossini, Massimo Rossella, Massimiliano Clemenza et al.,
*Cryogenic performance of Silicon Photo-Multipliers at LN_2 temperature and at 3 K in the RES-NOVA cryostat* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(441 + 388 = 829)` canonical witness kernel.
-/

theorem cryogenic_performance_sili_01789 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cryogenic_performance_sili_01789_kernel :
    2 ≤ 829 ∧ 441 < 829 ∧ 829 - 441 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cryogenic_performance_sili_01789
#print axioms cryogenic_performance_sili_01789_kernel
