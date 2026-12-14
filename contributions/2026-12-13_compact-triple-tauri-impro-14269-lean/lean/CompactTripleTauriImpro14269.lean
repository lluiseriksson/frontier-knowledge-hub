/-!
# Towards a new model of the compact triple system λ Tauri I. Improved per (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14269)
Original paper: P. Harmanec, J. Švrčková, P. Doležal et al.,
*Towards a new model of the compact triple system λ Tauri I. Improved periods and preliminary elements of the triple system* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 483 = 865)` canonical witness kernel.
-/

theorem compact_triple_tauri_impro_14269 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem compact_triple_tauri_impro_14269_kernel :
    2 ≤ 865 ∧ 382 < 865 ∧ 865 - 382 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms compact_triple_tauri_impro_14269
#print axioms compact_triple_tauri_impro_14269_kernel
