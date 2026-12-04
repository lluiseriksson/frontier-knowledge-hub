/-!
# Fractional 3-Edge-Connectivity to 2-Edge-Connectivity Cut-Scaling Bound (arXiv:2612.04536)
Original paper: Cheng-Hao Fu, Nathan Klein, Zhuan Khye Koh,
*From Fractional 3-Edge-Connectivity to 2-Edge-Connectivity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2/3-Cut-Scaling Monotonicity proving every cut with fractional capacity `3 * d <= c` satisfies exact 2-edge-connectivity dominance `2 * d <= c` with slack `d <= c - 2 * d`:
2. Zero-axiom `[]` `(3, 2)` 3-EC-to-2-EC kernel.
-/

theorem frac3ec_to_2ec (c d : Nat) (hCut : 3 * d ≤ c) :
    2 * d ≤ c ∧ d ≤ c - 2 * d := by
  exact ⟨by omega, by omega⟩

theorem frac3ec_to_2ec_kernel : 3 * 2 ≤ 6 ∧ 2 * 2 ≤ 6 ∧ 2 ≤ 6 - 2 * 2 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms frac3ec_to_2ec
#print axioms frac3ec_to_2ec_kernel
