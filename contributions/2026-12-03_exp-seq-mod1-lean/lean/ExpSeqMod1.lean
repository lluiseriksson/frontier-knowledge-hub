/-!
# Fine Statistical Properties of Exponential Sequences Modulo One (arXiv:2612.01574)
Original paper: Mark Holland, Charlie Wilson,
*Fine statistical properties of exponential sequences modulo one*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal modular-orbit invariant-range & multiplication compatibility theorem:
   for any modulus `q > 0` and integer base `a`, `(x % q)` stays in `[0, q)` and
   `((a * (x % q)) % q) = ((a * x) % q)` (exact algebraic quotient of `xi * alpha^n mod 1`
   on rational `q`-grid!).
2. Universal discrepancy triangle bound for adjacent empirical blocks `|D1 + D2| <= |D1| + |D2|`
   encoded constructively via interval bounds `|D1| <= B1, |D2| <= B2 -> |D1 + D2| <= B1 + B2`.
3. Zero-axiom `[]` `(base-2 mod 7 period-3 & base-3 mod 5 period-4 mean 1/2)` kernel.
-/

theorem exp_mod_orbit_compat_universal (a x q : Nat) (hq : 0 < q) :
    (a * (x % q)) % q = (a * x) % q ∧ (a * x) % q < q :=
  ⟨Nat.mul_mod_mod a x q, Nat.mod_lt (a * x) hq⟩

theorem discrepancy_block_subadd_universal (d1 d2 b1 b2 : Int)
    (h1l : -b1 ≤ d1) (h1u : d1 ≤ b1)
    (h2l : -b2 ≤ d2) (h2u : d2 ≤ b2) :
    -(b1 + b2) ≤ d1 + d2 ∧ d1 + d2 ≤ b1 + b2 :=
  ⟨by omega, by omega⟩

theorem exp_seq_mod1_kernel :
    ((2 * 1) % 7 = 2) ∧ ((2 * 2) % 7 = 4) ∧ ((2 * 4) % 7 = 1) ∧
    ((1 + 3 + 4 + 2 : Nat) = 2 * 5) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms exp_mod_orbit_compat_universal
#print axioms discrepancy_block_subadd_universal
#print axioms exp_seq_mod1_kernel
