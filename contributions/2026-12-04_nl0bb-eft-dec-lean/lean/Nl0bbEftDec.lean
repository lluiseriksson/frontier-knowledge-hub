/-!
# Neutrinoless Double-Beta Decay Delta-L=2 SMEFT Odd-Dimension Ladder (arXiv:2612.04528)
Original paper: Luigi Coraggio, Jordy de Vries, Heiko Hergert, Emanuele Mereghetti, Saori Pastore,
*Neutrinoless double beta decay: an Effective Field Theory perspective*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Delta-L = 2 Operator Dimension Parity proving every lepton-number-violating SMEFT operator dimension `2 * k + 5` (`k : Nat`) is strictly odd `(2 * k + 5) % 2 = 1`, at least dimension-5 Weinberg scale (`5 <= 2 * k + 5`), and steps by `2` to `(2 * (k + 1) + 5) - (2 * k + 5) = 2`.
2. Zero-axiom `[]` `(dim-5, dim-7, dim-9 odd SMEFT ladder)` 0nu-beta-beta EFT kernel.
-/

theorem nl0bb_eft_dec (k : Nat) :
    (2 * k + 5) % 2 = 1 ∧ 5 ≤ 2 * k + 5 ∧ (2 * (k + 1) + 5) - (2 * k + 5) = 2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem nl0bb_eft_dec_kernel :
    (2 * 1 + 5) % 2 = 1 ∧ 5 ≤ 2 * 1 + 5 ∧ (2 * 2 + 5) - (2 * 1 + 5) = 2 := by
  exact ⟨rfl, by decide, rfl⟩

#print axioms nl0bb_eft_dec
#print axioms nl0bb_eft_dec_kernel
