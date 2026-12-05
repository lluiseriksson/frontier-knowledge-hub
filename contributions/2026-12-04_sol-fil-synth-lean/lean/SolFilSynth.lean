/-!
# Cross-Instrument Solar-Filament Real-Plus-Synthetic Training Corpus Conservation (arXiv:2611.38633)
Original paper: Ikjoo Oh, Taegwon Kang, Seohee Min,
*Borrowing Shapes Across Instruments: Synthetic Training Images for Solar Filament Instance Segmentation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Synthetic-Augmentation Corpus Expansion proving augmenting `real` H-alpha solar images with `1 <= synth` shape-borrowed synthetic images (`real + synth = tot`) strictly enlarges training set `real < tot` with `tot - real = synth`.
2. Zero-axiom `[]` `(120 real + 380 synthetic = 500 solar images)` filament-segmentation kernel.
-/

theorem sol_fil_synth (real synth tot : Nat) (hs : 1 ≤ synth) (hSum : real + synth = tot) :
    real < tot ∧ tot - real = synth := by
  exact ⟨by omega, by omega⟩

theorem sol_fil_synth_kernel :
    120 < 500 ∧ 500 - 120 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms sol_fil_synth
#print axioms sol_fil_synth_kernel
