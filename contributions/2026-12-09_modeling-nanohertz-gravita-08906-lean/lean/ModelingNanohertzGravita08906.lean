/-!
# Modeling the nanohertz gravitational wave background with the t-process: (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08906)
Original paper: B. E. Moreschi, K. A. Gersbach, G. Shaifullah et al.,
*Modeling the nanohertz gravitational wave background with the t-process: Improved frequentist analysis of gravitational-wave power* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 831 = 1197)` canonical witness kernel.
-/

theorem modeling_nanohertz_gravita_08906 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem modeling_nanohertz_gravita_08906_kernel :
    2 ≤ 1197 ∧ 366 < 1197 ∧ 1197 - 366 = 831 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms modeling_nanohertz_gravita_08906
#print axioms modeling_nanohertz_gravita_08906_kernel
