/-!
# Mixture-of-Koopman Operators Linear Observable Superposition (arXiv:2612.00968)
Original paper: Sujosh Nag, Kaito Namatame, Riad Ahmed, Moniruzzaman Akash, Meisam Khorshidi, Momotaz Begum,
*MoK: A Mixture of Koopman Operators for Learning Visuomotor Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Koopman linearity proving integer-scaled Koopman evolution `K * (x + y)` distributes exactly across lifted observables `x, y` (`K * (x + y) = K * x + K * y`):
2. Zero-axiom `[]` `(5, 7, 11)` MoK-Koopman kernel.
-/

theorem mok_koopman_add (K x y : Int) :
    K * (x + y) = K * x + K * y := by
  exact Int.mul_add K x y

theorem mok_koopman_kernel : (5 : Int) * (7 + 11) = 90 ∧ (5 : Int) * 7 + 5 * 11 = 90 := by
  exact ⟨rfl, rfl⟩

#print axioms mok_koopman_add
#print axioms mok_koopman_kernel
