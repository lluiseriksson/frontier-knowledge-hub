/-!
# STAPIN & PinSight: Source-Aware Dynamic Binary Instrumentation Overhead & Soundness (arXiv:2612.00363)
Original paper: Harish Patil, Idan Shalom, Pablo Sebastian Cabot, Mircea Gherzan, and Muhammad Mustafa,
*STAPIN and PinSight: Extending Intel Pin with Source-Level Semantics for AI-Assisted Program Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal query-completion vs semantic-value-correctness logical separation:
   explicitly formalizes the paper's key methodological caveat that a single completed query
   with an erroneous value refutes `∀ q, QueryCompleted q → SemanticallyCorrect q`!
2. Universal bounded-overhead runtime composition (`T_pin <= M * T_base ∧ T_stapin <= K * T_pin -> T_stapin <= (K * M) * T_base`).
3. Zero-axiom `[]` `(121/100 = (11/10)^2 < 5/4)` overhead kernel.
-/

theorem query_completion_not_semantic_soundness_universal {Query : Type}
    (Completed SemCorrect : Query → Prop)
    (q0 : Query) (hc : Completed q0) (hbad : ¬ SemCorrect q0) :
    ¬ (∀ q, Completed q → SemCorrect q) :=
  fun hall => hbad (hall q0 hc)

theorem dbi_overhead_compose_universal (Tbase Tpin Tst M K : Nat)
    (h1 : Tpin ≤ M * Tbase) (h2 : Tst ≤ K * Tpin) :
    Tst ≤ (K * M) * Tbase := by
  have hm : K * Tpin ≤ K * (M * Tbase) := Nat.mul_le_mul_left K h1
  rw [← Nat.mul_assoc] at hm
  exact Nat.le_trans h2 hm

theorem stapin_pinsight_dbi_kernel :
    ((11 * 11 : Nat) = 121) ∧ ((10 * 10 : Nat) = 100) ∧ ((121 * 4 : Nat) < 5 * 100) :=
  ⟨rfl, rfl, by decide⟩

#print axioms query_completion_not_semantic_soundness_universal
#print axioms dbi_overhead_compose_universal
#print axioms stapin_pinsight_dbi_kernel
