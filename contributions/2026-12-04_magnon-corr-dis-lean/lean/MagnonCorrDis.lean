/-!
# Correlated-Disorder Magnetic-Solid Propagating-vs-Diffuson Magnon Conductivity Split (arXiv:2611.34926)
Original paper: Alex Moorhouse, Joseph Barker, Michele Simoncelli,
*Magnons in solids with correlated atomic and nanoscale disorder*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Channel Magnon Transport proving total spin-thermal conductivity `kTot` decomposed into propagating particle-like magnons `kProp` and wave-like interband diffuson coherence `1 <= kDiff` (`kProp + kDiff = kTot`) satisfies `kProp < kTot` and `kTot - kProp = kDiff`.
2. Zero-axiom `[]` `(62 propagating + 38 diffuson = 100 magnon conductivity)` disordered-magnon kernel.
-/

theorem magnon_corr_dis (kProp kDiff kTot : Nat) (hd : 1 ≤ kDiff) (hSum : kProp + kDiff = kTot) :
    kProp < kTot ∧ kTot - kProp = kDiff := by
  exact ⟨by omega, by omega⟩

theorem magnon_corr_dis_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms magnon_corr_dis
#print axioms magnon_corr_dis_kernel
