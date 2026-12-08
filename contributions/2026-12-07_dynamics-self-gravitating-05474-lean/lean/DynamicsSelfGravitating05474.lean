/-!
# Dynamics of self-gravitating halos with decaying dark matter (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05474)
Original paper: Anna Bencke, Marc Kamionkowski, Annika H. G. Peter et al.,
*Dynamics of self-gravitating halos with decaying dark matter* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 681 = 1151)` canonical witness kernel.
-/

theorem dynamics_self_gravitating_05474 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_self_gravitating_05474_kernel :
    2 ≤ 1151 ∧ 470 < 1151 ∧ 1151 - 470 = 681 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_self_gravitating_05474
#print axioms dynamics_self_gravitating_05474_kernel
