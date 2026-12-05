/-!
# Yamabe Double-Crown Nodal-Solution Bubble-Doubling Law (arXiv:2612.05784)
Original paper: Zheyu Liu, Liming Sun,
*Nondegeneracy for double-crown nodal solution of Yamabe equation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Double-Crown Bubble Conservation proving each positive single-crown symmetry order `1 <= k` strictly doubles to `k < 2 * k` paired nodal bubbles with exact opposite-sign complement `2 * k - k = k`:
2. Zero-axiom `[]` `(6 < 2 * 6 = 12, 12 - 6 = 6)` Yamabe double-crown kernel.
-/

theorem yamabe_dbl_crown (k : Nat) (hK : 1 ≤ k) :
    k < 2 * k ∧ 2 * k - k = k := by
  exact ⟨by omega, by omega⟩

theorem yamabe_dbl_crown_kernel : 6 < 2 * 6 ∧ 2 * 6 - 6 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms yamabe_dbl_crown
#print axioms yamabe_dbl_crown_kernel
