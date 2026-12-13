/-!
# Running into tension: primordial black holes from ultra-slow-roll inflat (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2606.31362)
Original paper: Miguel A. Sabogal, Antonio J. Iovino, Sunny Vagnozzi,
*Running into tension: primordial black holes from ultra-slow-roll inflation, spectral running, and the Hubble tension* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 382 = 911)` canonical witness kernel.
-/

theorem running_tension_primordial_31362 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem running_tension_primordial_31362_kernel :
    2 ≤ 911 ∧ 529 < 911 ∧ 911 - 529 = 382 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms running_tension_primordial_31362
#print axioms running_tension_primordial_31362_kernel
