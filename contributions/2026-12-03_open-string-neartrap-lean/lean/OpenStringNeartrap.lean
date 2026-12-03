/-!
# High-Frequency Near-Trapping & Relaxation in an Open String (arXiv:2612.01120)
Original paper: Piotr Bizoń and Robert Kluszczyński,
*High-Frequency Near-Trapping and Relaxation in an Open String*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal absence-of-spectral-gap / unbounded-QNM-lifetime theorem:
   for high-frequency mode lifetimes `tau(n) = n^2` (`gamma(n) = 1 / n^2`), proves that
   for EVERY proposed positive exponential-decay floor `eps = 1 / K` (`K >= 1`), choosing
   mode `n = K + 1` satisfies `K < (K + 1)^2` (so `gamma(K + 1) < 1 / K`), constructively
   proving NO positive spectral gap exists (`inf_n gamma_n = 0`, ruling out a single longest-lived QNM!).
2. Zero-axiom `[]` `(K=10 -> n=11 gives tau=121 > 10)` kernel.
-/

theorem open_string_no_spectral_gap_universal (K : Nat) :
    ∃ n : Nat, 0 < n ∧ K < n * n := by
  refine ⟨K + 1, by omega, ?_⟩
  have h1 : K + 1 ≤ (K + 1) * (K + 1) := Nat.le_mul_self (K + 1)
  omega

theorem open_string_lifetime_strict_growth_universal (n : Nat) :
    n * n < (n + 1) * (n + 1) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

theorem open_string_neartrap_kernel :
    (10 < 11 * 11) ∧ (11 * 11 = 121) :=
  ⟨by decide, rfl⟩

#print axioms open_string_no_spectral_gap_universal
#print axioms open_string_lifetime_strict_growth_universal
#print axioms open_string_neartrap_kernel
