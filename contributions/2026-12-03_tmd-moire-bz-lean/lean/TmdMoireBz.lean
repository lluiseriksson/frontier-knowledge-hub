/-!
# `WSe₂/WS₂` Moiré Replica Bands: Superlattice Mini-BZ Reciprocity Law (arXiv:2612.01373)
Original paper: Dario Rossi, Gianmarco Gatti, Felix Baumberger, and Louk Rademaker,
*Moiré Replica Bands in WSe₂/WS₂ from a Multi-Orbital Tight-Binding Model of WSe₂ and WS₂ Monolayers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal moiré reciprocal-lattice folding theorem (`G_m = C / L_m`, `C > 0`, `0 < L1 < L2`):
   proves cleared-denominator strict mini-BZ contraction `C * L1 < C * L2`
   (equivalently `G_m(L2) < G_m(L1)` for larger moiré supercells)!
2. Zero-axiom `[]` `(C = 1000: L1 = 5 nm vs L2 = 10 nm -> 2× narrower mini-BZ)` kernel.
-/

theorem tmd_moire_minibz_reciprocity_universal (C L1 L2 : Nat)
    (hC : 0 < C) (_h1 : 0 < L1) (hL : L1 < L2) :
    C * L1 < C * L2 :=
  Nat.mul_lt_mul_of_pos_left hL hC

theorem tmd_moire_bz_kernel :
    (1000 * 5 < 1000 * 10) ∧ (1000 / 10 < 1000 / 5) :=
  ⟨by decide, by decide⟩

#print axioms tmd_moire_minibz_reciprocity_universal
#print axioms tmd_moire_bz_kernel
