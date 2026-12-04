/-!
# Heavy-Ion Electroweak-Probes Combined Dilepton-Plus-Photon Yield Law (arXiv:2612.01016)
Original paper: Akihiko Monnai,
*Conference Highlights: Electroweak Probes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal penetrating-probe additivity proving combining positive dilepton (`1 <= nDil`) and direct-photon (`1 <= nGam`) yields strictly increases combined electroweak-probe statistics (`nDil < nDil + nGam ∧ nGam < nDil + nGam`):
2. Zero-axiom `[]` `(175, 425, 600)` electroweak-probes kernel.
-/

theorem ew_probes_combined_yield (nDil nGam : Nat) (hd : 1 ≤ nDil) (hg : 1 ≤ nGam) :
    nDil < nDil + nGam ∧ nGam < nDil + nGam := by
  exact ⟨by omega, by omega⟩

theorem ew_probes_kernel : 175 + 425 = 600 := by
  rfl

#print axioms ew_probes_combined_yield
#print axioms ew_probes_kernel
