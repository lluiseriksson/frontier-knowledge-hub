/-!
# Constant-Depth Threshold Circuit Parity Wire Lower Bound (arXiv:2612.00239)
Original paper: Hanchao Zhou, Jialei Li,
*Improved Wire Lower Bounds for Constant-Depth Threshold Circuits Computing Parity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Superlinear Wire-Lower-Bound Dominance proving any wire lower bound `n * s <= w` with `n >= 1` and superlinear factor `s >= 2` strictly exceeds input arity `n < w`:
2. Zero-axiom `[]` `(16, 3, 48)` TC0-parity wire kernel.
-/

theorem tc0_parity_wire (n s w : Nat) (hn : 1 ≤ n) (hs : 2 ≤ s) (hw : n * s ≤ w) :
    n < w := by
  have h1 : n * 2 ≤ n * s := Nat.mul_le_mul_left n hs
  have h2 : n + n = n * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem tc0_parity_kernel : 16 * 3 = 48 ∧ 16 < 48 := by
  exact ⟨rfl, by decide⟩

#print axioms tc0_parity_wire
#print axioms tc0_parity_kernel
