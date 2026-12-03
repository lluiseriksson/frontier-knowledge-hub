/-!
# Flow-Focusing & Flow-Blurring Atomization: Gas-to-Liquid Mass-Fraction Theorem (arXiv:2612.02141)
Original paper: Wayne Strasser and Nathaniel Morgan,
*Flow-Focusing and Flow-Blurring: The In-Between Regime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-fluid atomizer gas-mass-fraction monotonicity theorem (`Yg = mg / (mg + ml)`):
   for positive liquid flow rate `ml > 0` and gas flow rates `0 < mg1 < mg2`, proves cleared-denominator
   strict gas-fraction increase `mg1 * (mg2 + ml) < mg2 * (mg1 + ml)` AND `mg1 < mg1 + ml`!
2. Zero-axiom `[]` `(ml = 4: mg1 = 1 -> Yg = 1/5 < 1/3 = Yg at mg2 = 2)` kernel.
-/

theorem atomizer_glr_gas_fraction_universal (ml mg1 mg2 : Nat)
    (hml : 0 < ml) (_hg1 : 0 < mg1) (hg : mg1 < mg2) :
    mg1 * (mg2 + ml) < mg2 * (mg1 + ml) ∧ mg1 < mg1 + ml := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm mg1 mg2]
  have hlt : mg1 * ml < mg2 * ml := Nat.mul_lt_mul_of_pos_right hg hml
  exact ⟨by omega, by omega⟩

theorem atomizer_glr_frac_kernel :
    (1 * (2 + 4) < 2 * (1 + 4)) ∧ (1 + 4 = 5) ∧ (2 + 4 = 6) :=
  ⟨by decide, rfl, rfl⟩

#print axioms atomizer_glr_gas_fraction_universal
#print axioms atomizer_glr_frac_kernel
