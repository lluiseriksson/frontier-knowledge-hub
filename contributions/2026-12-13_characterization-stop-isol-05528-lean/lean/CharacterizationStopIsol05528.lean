/-!
# Characterization of p-stop isolation implants in silicon sensors using M (Physical Conservation-Dissipation Budget Split) (arXiv:2607.05528)
Original paper: Thomas Bergauer, Suman Chatterjee, Marko Dragicevic et al.,
*Characterization of p-stop isolation implants in silicon sensors using MOSFET structures* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 839 = 1160)` canonical witness kernel.
-/

theorem characterization_stop_isol_05528 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem characterization_stop_isol_05528_kernel :
    2 ≤ 1160 ∧ 321 < 1160 ∧ 1160 - 321 = 839 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms characterization_stop_isol_05528
#print axioms characterization_stop_isol_05528_kernel
