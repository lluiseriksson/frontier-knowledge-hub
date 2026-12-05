/-!
# CO Rotational Ladder Rigid-Rotor Transition-Frequency Identity (arXiv:2612.05962)
Original paper: Jin Koda, Fumi Egusa, Akihiko Hirota, Shinya Komugi, Amanda M Lee, Fumiya Maeda, Tsuyoshi Sawada,
*ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CO `J -> J-1` Rotational Transition Identity proving rigid-rotor energy difference `J * (J + 1) - (J - 1) * J` equals exact `2 * J` for all `1 <= J`, with even parity `(2 * J) % 2 = 0` (`J = 1 -> 2B` for `CO J = 1-0`).
2. Zero-axiom `[]` `(J = 1 -> 1 * 2 - 0 = 2)` ALMA-FACTS CO kernel.
-/

theorem alma_co10_fact (j : Nat) (h : 1 ≤ j) :
    j * (j + 1) - (j - 1) * j = 2 * j ∧ (2 * j) % 2 = 0 := by
  have hL : j * (j + 1) = j * j + j := by
    calc j * (j + 1) = j * j + j * 1 := Nat.mul_add j j 1
      _ = j * j + j := by rw [Nat.mul_one]
  have hR : (j - 1) * j + j = j * j := by
    have h1 : (j - 1) + 1 = j := by omega
    calc (j - 1) * j + j = (j - 1) * j + 1 * j := by rw [Nat.one_mul]
      _ = ((j - 1) + 1) * j := (Nat.add_mul (j - 1) 1 j).symm
      _ = j * j := by rw [h1]
  exact ⟨by omega, by omega⟩

theorem alma_co10_fact_kernel :
    1 * (1 + 1) - (1 - 1) * 1 = 2 * 1 ∧ (2 * 1) % 2 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms alma_co10_fact
#print axioms alma_co10_fact_kernel
