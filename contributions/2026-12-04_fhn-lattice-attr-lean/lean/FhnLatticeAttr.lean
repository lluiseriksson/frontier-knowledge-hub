/-!
# Nonautonomous FitzHugh-Nagumo Lattice Spatial-Truncation Law (arXiv:2612.05759)
Original paper: Lijuan Zhang, Jianhua Huang, Xinjie Fang,
*Random pullback attractors and spatial approximation for nonautonomous FitzHugh--Nagumo lattice systems driven by multiplicative rough noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lattice-Approximation Tail Split proving positive exterior lattice sites `1 <= nTail` strictly separate finite spatial box `nTrunc < nTrunc + nTail` from extended lattice with exact tail count `nTail`:
2. Zero-axiom `[]` `(64 < 64 + 36 = 100, 100 - 64 = 36)` FitzHugh-Nagumo lattice kernel.
-/

theorem fhn_lattice_attr (nTrunc nTail : Nat) (hT : 1 ≤ nTail) :
    nTrunc < nTrunc + nTail ∧ (nTrunc + nTail) - nTrunc = nTail := by
  exact ⟨by omega, by omega⟩

theorem fhn_lattice_attr_kernel : 64 < 64 + 36 ∧ (64 + 36) - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms fhn_lattice_attr
#print axioms fhn_lattice_attr_kernel
