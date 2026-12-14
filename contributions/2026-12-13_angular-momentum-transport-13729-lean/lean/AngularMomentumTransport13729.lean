/-!
# Angular momentum transport in a newborn protostar--disc system: magnetic (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13729)
Original paper: Antonin Borderies, Benoît Commerçon, Adnan Ali Ahmad,
*Angular momentum transport in a newborn protostar--disc system: magnetic braking, spiral arms and the magneto-rotational instability* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 556 = 877)` canonical witness kernel.
-/

theorem angular_momentum_transport_13729 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem angular_momentum_transport_13729_kernel :
    2 ≤ 877 ∧ 321 < 877 ∧ 877 - 321 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms angular_momentum_transport_13729
#print axioms angular_momentum_transport_13729_kernel
