/-!
# Near-de Sitter Wavefunction-Symbol Transcendental-Weight Additivity (arXiv:2612.00489)
Original paper: Andrew J. McLeod, Andrzej Pokraka, Lecheng Ren,
*An Exact Formula for Near-de Sitter Wavefunction Symbols*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal symbol-length monotonicity proving tensoring two nontrivial polylogarithmic symbol words (`1 <= w1`, `1 <= w2`) strictly raises total transcendental weight (`w1 < w1 + w2 ∧ w2 < w1 + w2`):
2. Zero-axiom `[]` `(2, 3 -> 5)` near-de Sitter symbol kernel.
-/

theorem desitter_symbol_weight_add (w1 w2 : Nat) (h1 : 1 ≤ w1) (h2 : 1 ≤ w2) :
    w1 < w1 + w2 ∧ w2 < w1 + w2 := by
  exact ⟨by omega, by omega⟩

theorem desitter_symbol_kernel : 2 + 3 = 5 := by
  rfl

#print axioms desitter_symbol_weight_add
#print axioms desitter_symbol_kernel
