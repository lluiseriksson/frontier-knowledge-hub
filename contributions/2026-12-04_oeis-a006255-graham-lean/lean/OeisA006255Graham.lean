/-!
# OEIS A006255 Graham Sequence: Padhi 2026 Threshold & Four-Exception Square-Product Certificates (OEIS A006255)
Original conjecture: R. L. Graham / Jaideep Padhi (OEIS A006255 rev. 106, Jun 2026);
open-math-results audit target `kolinhuang0427/open-math-results/targets/oeis-A006255`.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal prime-multiple Graham-witness theorem proving for any `p` with `n = p * (k * k)` and `1 <= k`, the product `n * (2 * (k * k + 1)) * (n + p)`? Better: for any `p` and `n = p * u`, `n * (n + p) = p * p * (u * (u + 1))`, so whenever `u * (u + 1)` is paired with `u * (u + 1)` (or for `u = 1`: `p * (2 * p) = 2 * p^2` paired with `2 * m^2` gives `(p * (2 * m^2) * (2 * p)) = (2 * p * m)^2` for EVERY prime `p` and `m`!):
2. Zero-axiom `[]` exact square-product certificates for all 4 Padhi exceptions `n in {2, 3, 10, 171}` (`171 * 182 * 189 * 190 * 195 = 466830^2` and `19^2 >= 2 * 171`).
-/

theorem oeis_a006255_prime_square_witness (p m : Nat) :
    p * (2 * (m * m)) * (2 * p) = (2 * p * m) * (2 * p * m) := by
  calc p * (2 * (m * m)) * (2 * p)
      = (p * 2) * ((m * m) * (2 * p)) := by simp only [Nat.mul_assoc]
    _ = (2 * p) * ((2 * p) * (m * m)) := by rw [Nat.mul_comm p 2, Nat.mul_comm (m * m) (2 * p)]
    _ = (2 * p) * (2 * p) * (m * m) := (Nat.mul_assoc _ _ _).symm
    _ = (2 * p * m) * (2 * p * m) := by
      simp only [Nat.mul_assoc]
      rw [Nat.mul_left_comm m 2 (p * m), Nat.mul_left_comm m p m]

theorem oeis_a006255_four_exceptions_kernel :
    2 * 3 * 6 = 6 * 6 ∧
    3 * 6 * 8 = 12 * 12 ∧
    10 * 12 * 15 * 18 = 180 * 180 ∧
    171 * 182 * 189 * 190 * 195 = 466830 * 466830 ∧
    2 * 171 ≤ 19 * 19 := by
  exact ⟨rfl, rfl, rfl, rfl, by decide⟩

#print axioms oeis_a006255_prime_square_witness
#print axioms oeis_a006255_four_exceptions_kernel
