/-!
# Ansible Hardcoded-Secret Detection: Exact Harmonic-Mean `F₁` Bracket & `HM ≤ AM` (arXiv:2612.03789)
Original paper: Matteo Grella, Willem Jonker, Andrea Continella, and Luca Mariot,
*Guard: Robust Detection of Hardcoded Secrets in Ansible Playbooks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal harmonic-mean `F₁` bracket & `HM ≤ AM` theorem (`F1 = 2 * P * R / (P + R)`):
   for positive integers `P <= R` (`P > 0`), proves cleared-denominator exact ordering:
   `P * (P + R) <= 2 * P * R <= R * (P + R)` (i.e. `min(P, R) <= F1 <= max(P, R)`) AND
   `4 * P * R <= (P + R)²` (i.e. `F1 <= (P + R) / 2`, harmonic mean never exceeds arithmetic mean!)!
2. Zero-axiom `[]` `(P = 8, R = 10 -> 8 * 18 = 144 <= 160 <= 180 = 10 * 18, 4*80 = 320 <= 324 = 18²)` kernel.
-/

theorem f1_harmonic_mean_bracket_and_hm_am_universal (P R : Nat) (hPR : P ≤ R) :
    P * (P + R) ≤ 2 * (P * R) ∧
    2 * (P * R) ≤ R * (P + R) ∧
    4 * (P * R) ≤ (P + R) * (P + R) := by
  have h1 : P * (P + R) = P * P + P * R := Nat.mul_add P P R
  have h2 : R * (P + R) = P * R + R * R := by rw [Nat.mul_add, Nat.mul_comm R P]
  have h3 : (P + R) * (P + R) = P * P + 2 * (P * R) + R * R := by
    simp only [Nat.add_mul, Nat.mul_add]; rw [Nat.mul_comm R P]; omega
  have hpp : P * P ≤ P * R := Nat.mul_le_mul_left P hPR
  have hrr : P * R ≤ R * R := Nat.mul_le_mul_right R hPR
  have hsq : 4 * (P * R) ≤ (P + R) * (P + R) := by
    obtain ⟨d, rfl⟩ : ∃ d, R = P + d := ⟨R - P, by omega⟩
    simp only [Nat.add_mul, Nat.mul_add]
    rw [Nat.mul_comm d P]
    omega
  rw [h1, h2]
  exact ⟨by omega, by omega, hsq⟩

theorem ansible_secret_f1_kernel :
    (8 * 18 ≤ 2 * (8 * 10)) ∧ (2 * (8 * 10) ≤ 10 * 18) ∧ (4 * (8 * 10) ≤ 18 * 18) :=
  ⟨by decide, by decide, by decide⟩

#print axioms f1_harmonic_mean_bracket_and_hm_am_universal
#print axioms ansible_secret_f1_kernel
