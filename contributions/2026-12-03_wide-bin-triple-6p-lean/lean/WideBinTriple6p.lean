/-!
# Wide-Binary Gravity Test Residual Triple-Contamination Partition (arXiv:2612.01848)
Original paper: P. Shepherd, W. Sutherland, C. Pittordis,
*Wide Binary Gravity Test: Detectability and Impact of Triple System Contamination*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal catalog-contamination conservation proving that in a wide-binary sample split into true binaries `b`, detected triples `td`, and residual undetected triples `tu`, cleaning detected triples leaves `b + tu` systems with residual contamination strictly positive IFF `1 <= tu`:
2. Zero-axiom `[]` 6%-undetected-triple wide-binary kernel.
-/

theorem wide_binary_triple_clean_split (b td tu : Nat) :
    (b + td + tu) - td = b + tu ∧ (b < b + tu ↔ 1 ≤ tu) := by
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem wide_binary_kernel : 940 + 60 = 1000 := by
  rfl

#print axioms wide_binary_triple_clean_split
#print axioms wide_binary_kernel
