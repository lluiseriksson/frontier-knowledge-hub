/-!
# Rare-Attack Network Intrusion Detection: Synthetic Prior-Shift Inflation Law (arXiv:2612.00810)
Original paper: Huiheng Li and Zikang Liu,
*Prior Shift in Disguise: Rethinking the Evaluation of Data Augmentation for Rare-Attack Network Intrusion Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal synthetic-augmentation prior-shift theorem (`0 < a < N`, `0 < s`):
   proves cleared-denominator strict class-prior inflation `a * (N + s) < (a + s) * N`
   (equivalently `a / N < (a + s) / (N + s)` whenever synthetic rare-attack flows are injected)!
2. Zero-axiom `[]` `(a = 10, N = 1000, s = 90 -> 10/1000 = 1% < 100/1090 ≈ 9.2%)` kernel.
-/

theorem nid_synthetic_prior_shift_universal (a N s : Nat)
    (_ha : 0 < a) (hlt : a < N) (hs : 0 < s) :
    a * (N + s) < (a + s) * N := by
  have h1 : a * (N + s) = a * N + a * s := Nat.mul_add a N s
  have h2 : (a + s) * N = a * N + s * N := Nat.add_mul a s N
  have h3 : a * s < N * s := Nat.mul_lt_mul_of_pos_right hlt hs
  rw [Nat.mul_comm N s] at h3
  omega

theorem nid_prior_shift_kernel :
    (10 * (1000 + 90) < (10 + 90) * 1000) ∧ (5 * (500 + 100) < (5 + 100) * 500) :=
  ⟨by decide, by decide⟩

#print axioms nid_synthetic_prior_shift_universal
#print axioms nid_prior_shift_kernel
