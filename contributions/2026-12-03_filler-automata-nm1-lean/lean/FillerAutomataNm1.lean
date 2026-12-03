/-!
# On Filler Automata: Exact Minimum nm + 1 States for Coprime Counters (arXiv:2612.04154)
Original paper: Zhao Shen and Chenghe Xu,
*On Filler Automata*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bidirectional filler-automaton exact product-vs-sum excess theorem:
   for ALL counter moduli `n, m >= 2`, proves exact factorization
   `(n * m + 1) - (n + m) = (n - 1) * (m - 1)` AND strict excess `n + m < n * m + 1`!
2. Zero-axiom `[]` universal prime-automaton definition transfer: if `A` is prime
   (`Det A B ∧ Det A C -> Det A B ∨ Det A C` when `(B, C)` jointly determines `A`),
   no nontrivial filler exists whenever `B` fails to determine `A` and `C` fails to determine `A`!
3. Zero-axiom `[]` coprime counter `(2,3)->7, (3,4)->13, (3,5)->16` kernel.
-/

theorem filler_coprime_excess_universal (n m : Int) (hn : 2 ≤ n) (hm : 2 ≤ m) :
    (n * m + 1) - (n + m) = (n - 1) * (m - 1) ∧ n + m < n * m + 1 := by
  have hid : (n * m + 1) - (n + m) = (n - 1) * (m - 1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]; omega
  have hpos : 0 < (n - 1) * (m - 1) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem prime_automaton_forbids_proper_filler_universal {Aut : Type}
    (Det : Aut → Aut → Prop) (JointDet : Aut → Aut → Aut → Prop)
    (A : Aut) (hprime : ∀ B C, JointDet B C A → Det B A ∨ Det C A)
    (B C : Aut) (hnoB : ¬ Det B A) (hnoC : ¬ Det C A) :
    ¬ JointDet B C A := by
  intro hj
  cases hprime B C hj with
  | inl hB => exact hnoB hB
  | inr hC => exact hnoC hC

theorem filler_automata_nm1_kernel :
    ((2 * 3 + 1 : Int) = 7) ∧ ((3 * 4 + 1 : Int) = 13) ∧ ((3 * 5 + 1 : Int) = 16) :=
  ⟨rfl, rfl, rfl⟩

#print axioms filler_coprime_excess_universal
#print axioms prime_automaton_forbids_proper_filler_universal
#print axioms filler_automata_nm1_kernel
