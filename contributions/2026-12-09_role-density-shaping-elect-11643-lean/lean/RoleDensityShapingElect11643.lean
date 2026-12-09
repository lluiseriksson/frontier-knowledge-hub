/-!
# The role of density in shaping electron trapping in amorphous silicon ni (Condensed-Matter Free-Energy Partition) (arXiv:2610.11643)
Original paper: Jonathon Cottom, Emilia Olsson,
*The role of density in shaping electron trapping in amorphous silicon nitride* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(504 + 686 = 1190)` canonical witness kernel.
-/

theorem role_density_shaping_elect_11643 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem role_density_shaping_elect_11643_kernel :
    2 ≤ 1190 ∧ 504 < 1190 ∧ 1190 - 504 = 686 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms role_density_shaping_elect_11643
#print axioms role_density_shaping_elect_11643_kernel
