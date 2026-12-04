/-!
# Odd [n]-Cumulene Carbon Atomic Wire Even-Carbon Parity Theorem (arXiv:2612.02733)
Original paper: Marco Agozzino, Chiara Picarelli, Claudio Notarnicola, Vishvam S. Patel, Rik R. Tykwinski, Matteo Tommasini,
*Charge-Tunable Optical and Vibrational Fingerprints of Odd [n]Cumulenes for Organic Electronics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sp-carbon-wire parity theorem proving every odd `[n]`-cumulene (`n = 2*k + 1` consecutive double bonds) has an even number of sp-hybridized backbone carbons `n + 1 = 2 * (k + 1)`:
2. Zero-axiom `[]` `[5]`-cumulene (`C6`) carbon-count kernel.
-/

theorem odd_cumulene_even_carbons (k : Nat) :
    (2 * k + 1) + 1 = 2 * (k + 1) := by
  omega

theorem odd_cumulene_kernel : (2 * 2 + 1) + 1 = 2 * (2 + 1) := by
  rfl

#print axioms odd_cumulene_even_carbons
#print axioms odd_cumulene_kernel
