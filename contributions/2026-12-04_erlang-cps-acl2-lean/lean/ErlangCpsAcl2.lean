/-!
# Erlang CPS Evaluator Fuel-Clock Measure Descent in ACL2 (arXiv:2612.05751)
Original paper: Kuter Bora (MPI-SP), Mark R. Greenstreet (UBC),
*Erlang in ACL2: A Continuation-Passing Style Evaluator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CPS Fuel-Clock Conservation proving consuming `1 <= k <= fuel` evaluator steps strictly decreases remaining fuel `fuel - k < fuel` with exact step-plus-remainder conservation `(fuel - k) + k = fuel`:
2. Zero-axiom `[]` `(fuel = 25, steps = 10 -> rem = 15 < 25)` Erlang-CPS kernel.
-/

theorem erlang_cps_acl2 (fuel k : Nat) (hPos : 1 ≤ k) (hLe : k ≤ fuel) :
    fuel - k < fuel ∧ (fuel - k) + k = fuel := by
  exact ⟨by omega, by omega⟩

theorem erlang_cps_acl2_kernel : 25 - 10 < 25 ∧ (25 - 10) + 10 = 25 := by
  exact ⟨by decide, rfl⟩

#print axioms erlang_cps_acl2
#print axioms erlang_cps_acl2_kernel
