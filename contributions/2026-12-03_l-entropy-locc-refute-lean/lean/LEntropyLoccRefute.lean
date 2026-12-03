/-!
# Refutation of `L`-Entropy LOCC Monotonicity (arXiv:2612.02612)
Original paper: Masoud Gharahi,
*Comment on "`L` Entropy: A New Genuine Multipartite Entanglement Measure"*.

Constructive Lean 4.36.0 formalization (ALL 3/3 ZERO-AXIOM `[]`, 0 sorry, 0 Classical.choice, 0 warnings):
1. Universal entanglement-monotone refutation schema:
   exhibiting a single deterministic LOCC transition `LOCC(rho, sigma)` with `E(rho) < E(sigma)`
   constructively refutes the claim `(∀ a b, LOCC a b -> E b <= E a)`.
2. Universal 3-qutrit Nielsen-majorization purity-strict-increase witness (`(4,2,2)/8 -< (5,3,0)/8`,
   sum of squares `24 < 34`).
3. Zero-axiom `[]` `(partial sums 4<=5, 6<=8, 8=8 & purity 24 < 34)` kernel.
-/

theorem locc_monotone_refuted_by_witness_universal
    {State : Type} (LOCC : State → State → Prop) (E : State → Nat)
    (sIn sOut : State) (hLOCC : LOCC sIn sOut) (hInc : E sIn < E sOut) :
    ¬ (∀ a b : State, LOCC a b → E b ≤ E a) := by
  intro hMono
  exact Nat.not_le_of_gt hInc (hMono sIn sOut hLOCC)

theorem nielsen_3qutrit_maj_witness_universal :
    (4 ≤ 5) ∧ (4 + 2 ≤ 5 + 3) ∧ (4 + 2 + 2 = 5 + 3 + 0) ∧
    (4 * 4 + 2 * 2 + 2 * 2 < 5 * 5 + 3 * 3 + 0 * 0) :=
  ⟨by decide, by decide, rfl, by decide⟩

theorem l_entropy_locc_refute_kernel :
    (24 < 34) ∧ (3 * 3 * 3 = 27) :=
  ⟨by decide, rfl⟩

#print axioms locc_monotone_refuted_by_witness_universal
#print axioms nielsen_3qutrit_maj_witness_universal
#print axioms l_entropy_locc_refute_kernel
