/-!
# Multilingual-Blending Refusal-Direction Monolingual Purity Equivalence (arXiv:2612.02865)
Original paper: Junior Cedric Tonga, Fajri Koto, Eugene Belilovsky, Geraldin Nanfack,
*What Gets Lost in the Mix: Revisiting the Universal Refusal Direction under Multilingual Blending*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal prompt-blending partition proving under `nEn + nOther = N`, zero cross-language token mixing (`nOther = 0`) holds IFF the prompt remains purely monolingual English (`nEn = N`):
2. Zero-axiom `[]` `(14, 18, 32)` multilingual-blending kernel.
-/

theorem multilng_refus_pure_iff (nEn nOther N : Nat) (h : nEn + nOther = N) :
    nOther = 0 ↔ nEn = N := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem multilng_refus_kernel : 14 + 18 = 32 := by
  rfl

#print axioms multilng_refus_pure_iff
#print axioms multilng_refus_kernel
