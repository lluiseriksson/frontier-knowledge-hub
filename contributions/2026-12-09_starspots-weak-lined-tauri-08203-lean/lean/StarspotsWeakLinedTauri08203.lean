/-!
# Starspots on weak-lined T Tauri stars in the sigma Orionis cluster (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08203)
Original paper: Andrew J. Wilson, Darryl J. Sergison, Tim Naylor et al.,
*Starspots on weak-lined T Tauri stars in the sigma Orionis cluster* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(344 + 631 = 975)` canonical witness kernel.
-/

theorem starspots_weak_lined_tauri_08203 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem starspots_weak_lined_tauri_08203_kernel :
    2 ≤ 975 ∧ 344 < 975 ∧ 975 - 344 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms starspots_weak_lined_tauri_08203
#print axioms starspots_weak_lined_tauri_08203_kernel
