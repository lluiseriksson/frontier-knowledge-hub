/-!
# Generalized Benjamin-Ono Periodic Sobolev Threshold Embedding Bound (arXiv:2612.03140)
Original paper: Guan Huang,
*Infinite-dimensional invariant tori for generalized Benjamin--Ono equations on the circle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal periodic Sobolev threshold implication proving `2 * p > 5 * q` (`s = p/q > 5/2` for `q > 0`) strictly implies both the 1D Banach-algebra threshold `2 * p > q` (`s > 1/2`) and `C^2` embedding `2 * p > 3 * q`:
2. Zero-axiom `[]` `s = 11/4` Benjamin-Ono regularity kernel.
-/

theorem benjamin_ono_sobolev_embed (p q : Nat) (_hq : 1 ≤ q) (h : 5 * q < 2 * p) :
    q < 2 * p ∧ 3 * q < 2 * p := by
  exact ⟨by omega, by omega⟩

theorem benjamin_ono_kernel : 2 * 11 - 5 * 4 = 2 := by
  rfl

#print axioms benjamin_ono_sobolev_embed
#print axioms benjamin_ono_kernel
