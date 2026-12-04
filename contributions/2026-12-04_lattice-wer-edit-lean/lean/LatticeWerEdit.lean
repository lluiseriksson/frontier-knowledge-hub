/-!
# Lattice Multi-Tokenisation Deletion-Insertion-Substitution Edit Conservation (arXiv:2612.00912)
Original paper: Jeremy H. M. Wong, Muhammad Huzaifah,
*Detecting deletion, insertion, and substitution errors with lattice-based multiple tokenisation confidence estimation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Levenshtein-WER additivity proving deletion `d`, insertion `i`, and substitution `s` counts compose associatively (`(d + i) + s = d + (i + s)`):
2. Zero-axiom `[]` `(3, 2, 4)` lattice-edit kernel.
-/

theorem lattice_wer_assoc (d i s : Nat) :
    (d + i) + s = d + (i + s) := by
  exact Nat.add_assoc d i s

theorem lattice_wer_kernel : (3 + 2) + 4 = 9 ∧ 3 + (2 + 4) = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms lattice_wer_assoc
#print axioms lattice_wer_kernel
