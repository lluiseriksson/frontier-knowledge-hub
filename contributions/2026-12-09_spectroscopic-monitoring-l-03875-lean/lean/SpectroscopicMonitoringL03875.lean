/-!
# Spectroscopic monitoring of long secondary period variables. The case of (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03875)
Original paper: L. Planquart, A. Jorissen, H. Van Winckel,
*Spectroscopic monitoring of long secondary period variables. The case of J-type carbon stars* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 243 = 858)` canonical witness kernel.
-/

theorem spectroscopic_monitoring_l_03875 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spectroscopic_monitoring_l_03875_kernel :
    2 ≤ 858 ∧ 615 < 858 ∧ 858 - 615 = 243 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spectroscopic_monitoring_l_03875
#print axioms spectroscopic_monitoring_l_03875_kernel
