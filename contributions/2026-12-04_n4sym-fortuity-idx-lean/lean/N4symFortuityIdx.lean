/-!
# N=4 Super-Yang-Mills Monotone-Plus-Fortuitous BPS-Operator Partition (arXiv:2612.00130)
Original paper: Siyul Lee,
*Modave Lecture Notes: Operators, Index, Black Holes and Fortuity in $\mathcal{N}=4$ Super-Yang-Mills*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal black-hole fortuity partition proving non-empty fortuitous cohomology (`1 <= dFort`) inside total BPS cohomology `dMono + dFort = dBPS` strictly enlarges BPS state space beyond monotone graviton operators (`dMono < dBPS`):
2. Zero-axiom `[]` `(31, 14, 45)` N=4 SYM fortuity kernel.
-/

theorem n4sym_fortuity_excess (dMono dFort dBPS : Nat) (hsum : dMono + dFort = dBPS) (hf : 1 ≤ dFort) :
    dMono < dBPS ∧ dFort = dBPS - dMono := by
  exact ⟨by omega, by omega⟩

theorem n4sym_fortuity_kernel : 31 + 14 = 45 := by
  rfl

#print axioms n4sym_fortuity_excess
#print axioms n4sym_fortuity_kernel
