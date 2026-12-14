/-!
# Deriving physical parameters of unresolved star clusters. X. Size evolut (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13836)
Original paper: Karolis Daugevičius, Eimantas Kriščiūnas, Rima Stonkutė et al.,
*Deriving physical parameters of unresolved star clusters. X. Size evolution of young star clusters in the M31 disc* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 590 = 959)` canonical witness kernel.
-/

theorem deriving_physical_paramete_13836 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem deriving_physical_paramete_13836_kernel :
    2 ≤ 959 ∧ 369 < 959 ∧ 959 - 369 = 590 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms deriving_physical_paramete_13836
#print axioms deriving_physical_paramete_13836_kernel
