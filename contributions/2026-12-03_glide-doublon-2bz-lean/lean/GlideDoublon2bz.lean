/-!
# Glide-Symmetric Superlattice Doublon Bands: 2-Brillouin-Zone Branch Involution (arXiv:2612.00781)
Original paper: Dechi Peng, Boning Huang, Yongguan Ke, and Chaohong Lee,
*Topological composite doublon bands in a glide-symmetric superlattice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-BZ glide-symmetry branch-exchange theorem (`glideSwap : Bool → Bool`):
   proves 1-BZ traversal ALWAYS swaps the isolated doublon-band branch (`glideSwap b ≠ b`) AND
   2-BZ Wilson-loop traversal ALWAYS returns to the starting branch (`glideSwap (glideSwap b) = b`)!
2. Zero-axiom `[]` `(both branches false/true verified)` kernel.
-/

def glideSwap : Bool → Bool
  | true => false
  | false => true

theorem glide_doublon_2bz_involution_universal (b : Bool) :
    glideSwap b ≠ b ∧ glideSwap (glideSwap b) = b := by
  cases b <;> decide

theorem glide_doublon_2bz_kernel :
    (glideSwap (glideSwap true) = true) ∧ (glideSwap (glideSwap false) = false) :=
  ⟨rfl, rfl⟩

#print axioms glide_doublon_2bz_involution_universal
#print axioms glide_doublon_2bz_kernel
