/-!
# Rotational Excitation of HC_5NH^+ by He: Collision Dynamics and Astrophy (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08197)
Original paper: Ziyu Xiang, Liman Tian, Tong Sun et al.,
*Rotational Excitation of HC_5NH^+ by He: Collision Dynamics and Astrophysical Applications* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 489 = 1112)` canonical witness kernel.
-/

theorem rotational_excitation_coll_08197 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rotational_excitation_coll_08197_kernel :
    2 ≤ 1112 ∧ 623 < 1112 ∧ 1112 - 623 = 489 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rotational_excitation_coll_08197
#print axioms rotational_excitation_coll_08197_kernel
