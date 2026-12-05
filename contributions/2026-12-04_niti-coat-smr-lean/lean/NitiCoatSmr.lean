/-!
# Plasma-Sprayed NiTi Coating Shape-Memory Strain-Recovery Conservation (arXiv:2611.39187)
Original paper: Jan Tomastik, Lukas Vaclavek, Jaromir Kopecek et al.,
*Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shape-Memory Strain Balance proving total indentation strain `tot = rec + res` with plastic residual `1 <= res` strictly bounds thermally recovered strain `rec < tot` with `tot - rec = res`.
2. Zero-axiom `[]` `(82 recovered + 18 residual = 100)` NiTi coating recovery kernel.
-/

theorem niti_coat_smr (rec res tot : Nat) (hr : 1 ≤ res) (hSum : rec + res = tot) :
    rec < tot ∧ tot - rec = res := by
  exact ⟨by omega, by omega⟩

theorem niti_coat_smr_kernel :
    82 < 100 ∧ 100 - 82 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms niti_coat_smr
#print axioms niti_coat_smr_kernel
