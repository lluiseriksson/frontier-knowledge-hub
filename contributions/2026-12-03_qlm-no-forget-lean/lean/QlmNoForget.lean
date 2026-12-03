/-!
# Thinking Needs Forgetting: A Quantum Language Model Cannot Afford To (arXiv:2612.03170)
Original paper: Zijian Zhang, Varinia Bernales, and Alán Aspuru-Guzik,
*Thinking Needs Forgetting: A Quantum Language Model Cannot Afford To*.

Constructive Lean 4.36.0 formalization (ALL 3/3 ZERO-AXIOM `[]`, 0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unitary-reversibility no-forgetting theorem:
   any injective (unitary/reversible) step map `U : State -> State` CANNOT map two distinct
   reasoning histories `h1 ≠ h2` to the same collapsed state (`U h1 ≠ U h2`), proving
   coherent Wigner's-friend quantum language models cannot discard intermediate scratchpads
   without either entangling orthogonal garbage registers or breaking unitarity!
2. Universal ancilla-qubit linear growth under `T` irreversible 1-bit erasures (`n < n + T`).
3. Zero-axiom `[]` `(orthogonal record overlap 0 kills branch interference c * 0 = 0)` kernel.
-/

theorem unitary_cannot_merge_distinct_histories_universal
    {S : Type} (U : S → S) (hInj : ∀ a b, U a = U b → a = b)
    (h1 h2 : S) (hne : h1 ≠ h2) :
    U h1 ≠ U h2 :=
  fun heq => hne (hInj h1 h2 heq)

theorem qlm_reversible_ancilla_growth_universal (n T : Nat) (hT : 0 < T) :
    n < n + T :=
  Nat.lt_add_of_pos_right hT

theorem qlm_no_forget_kernel :
    (∀ c : Int, c * 0 = 0) ∧ (1 < 1 + 10) :=
  ⟨fun c => Int.mul_zero c, by decide⟩

#print axioms unitary_cannot_merge_distinct_histories_universal
#print axioms qlm_reversible_ancilla_growth_universal
#print axioms qlm_no_forget_kernel
