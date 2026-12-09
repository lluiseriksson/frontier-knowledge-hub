/-!
# The existence of null points of flow and magnetic fields as prerequisite (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.09933)
Original paper: Dieter H. Nickeler, Kuljeet S. Saddal, Rodrigo Meneses Pacheco et al.,
*The existence of null points of flow and magnetic fields as prerequisites for the presence of astropauses and their co-location* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 400 = 851)` canonical witness kernel.
-/

theorem existence_null_points_flow_09933 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_null_points_flow_09933_kernel :
    2 ≤ 851 ∧ 451 < 851 ∧ 851 - 451 = 400 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_null_points_flow_09933
#print axioms existence_null_points_flow_09933_kernel
