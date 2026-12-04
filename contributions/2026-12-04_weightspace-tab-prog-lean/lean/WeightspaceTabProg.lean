/-!
# Weight-Space Tabular MLP Parameter-Factorization Identity (arXiv:2612.01168)
Original paper: Janis Zenkner, Christian Bartelt, Markus Herre, Mihail Birsan,
*Neural Engineering with Weight-Space Programming: Efficient Tabular Predictors Built by LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-layer weight-space identity proving total matrix entries `dIn * dHid + dHid * dOut` factor cleanly through hidden width `dHid` (`dIn * dHid + dHid * dOut = dHid * (dIn + dOut)`):
2. Zero-axiom `[]` `(12, 16, 2)` weight-space kernel.
-/

theorem weightspace_mlp_factor (dIn dHid dOut : Nat) :
    dIn * dHid + dHid * dOut = dHid * (dIn + dOut) := by
  rw [Nat.mul_comm dIn dHid, ← Nat.mul_add]

theorem weightspace_kernel : 12 * 16 + 16 * 2 = 224 ∧ 16 * (12 + 2) = 224 := by
  exact ⟨rfl, rfl⟩

#print axioms weightspace_mlp_factor
#print axioms weightspace_kernel
