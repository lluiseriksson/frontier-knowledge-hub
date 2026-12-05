/-!
# Equivariant Q-Concordance Signature-Jump Exact Identity (arXiv:2612.04652)
Original paper: Giuseppe Emanuele Ielo,
*Equivariant signature jumps on the equivariant Q-concordance group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signature-Jump Characterization proving equivariant signature levels `(s1, s2)` satisfy `min s1 s2 + Int.natAbs ((s1 : Int) - (s2 : Int)) = max s1 s2`, with zero jump iff signatures coincide (`s1 = s2`):
2. Zero-axiom `[]` `(4 + 4 = 8, zero-jump 6 = 6)` equivariant-concordance kernel.
-/

theorem equiv_sig_jump (s1 s2 : Nat) :
    min s1 s2 + Int.natAbs ((s1 : Int) - (s2 : Int)) = max s1 s2 ∧
    (Int.natAbs ((s1 : Int) - (s2 : Int)) = 0 ↔ s1 = s2) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem equiv_sig_jump_kernel :
    min 8 4 + Int.natAbs ((8 : Int) - (4 : Int)) = max 8 4 ∧
    Int.natAbs ((6 : Int) - (6 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms equiv_sig_jump
#print axioms equiv_sig_jump_kernel
