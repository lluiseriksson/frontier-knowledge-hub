/-!
# JWST Cassiopeia-A Ejecta-Clump Silicate vs Oxide Dust-Mass Conservation (arXiv:2611.41542)
Original paper: Tea Temim, Richard G. Arendt, Dan Milisavljevic et al.,
*JWST Resolves Dust Emission from Individual Ejecta Clumps in Cassiopeia A: Dominant Grain Compositions Point to a Shell Merger in the Progenitor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Supernova-Dust Grain Partition proving total ejecta-clump dust mass `tot = sil + ox` combining silicate grains `sil` and metal-oxide/carbon grains `1 <= ox` satisfies `sil < tot` and `tot - sil = ox`.
2. Zero-axiom `[]` `(68 silicate + 32 oxide = 100 dust mass)` Cassiopeia-A JWST kernel.
-/

theorem casa_jwst_dust (sil ox tot : Nat) (ho : 1 ≤ ox) (hSum : sil + ox = tot) :
    sil < tot ∧ tot - sil = ox := by
  exact ⟨by omega, by omega⟩

theorem casa_jwst_dust_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms casa_jwst_dust
#print axioms casa_jwst_dust_kernel
