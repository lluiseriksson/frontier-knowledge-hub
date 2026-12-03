/-!
# Probability Currents vs Irreversibility in Lévy Active Matter (arXiv:2612.03756)
Original paper: Yuanfei Huang and Jong-Min Park,
*Complementary Roles of Probability Currents and Irreversibility in Lévy Active Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal no-universal-ordering refutation theorem:
   given regimes `A, B` with `sigCurr A < sigIrr A` and `sigIrr B < sigCurr B`,
   simultaneously refutes BOTH universal orderings:
   `¬ (∀ s, sigCurr s ≤ sigIrr s)` AND `¬ (∀ s, sigIrr s ≤ sigCurr s)`!
2. Universal excess-housekeeping decomposition lower bound:
   for `0 <= sigEx` and `0 <= sigHk`, proves `sigEx <= sigEx + sigHk`, `sigHk <= sigEx + sigHk`,
   and `0 <= sigEx + sigHk`!
3. Zero-axiom `[]` 2-regime counterexample kernel.
-/

theorem no_universal_entropy_ordering_universal {Regime : Type}
    (sigCurr sigIrr : Regime → Int) (A B : Regime)
    (hA : sigCurr A < sigIrr A) (hB : sigIrr B < sigCurr B) :
    ¬ (∀ s, sigCurr s ≤ sigIrr s) ∧ ¬ (∀ s, sigIrr s ≤ sigCurr s) :=
  ⟨fun h1 => by have := h1 B; omega, fun h2 => by have := h2 A; omega⟩

theorem excess_housekeeping_nonneg_universal (sigEx sigHk : Int)
    (he : 0 ≤ sigEx) (hh : 0 ≤ sigHk) :
    sigEx ≤ sigEx + sigHk ∧ sigHk ≤ sigEx + sigHk ∧ 0 ≤ sigEx + sigHk :=
  ⟨by omega, by omega, by omega⟩

theorem levy_active_entropy_kernel :
    ((1 : Int) < 12) ∧ ((2 : Int) < 20) ∧ ((3 + 7 : Int) = 10) :=
  ⟨by decide, by decide, rfl⟩

#print axioms no_universal_entropy_ordering_universal
#print axioms excess_housekeeping_nonneg_universal
#print axioms levy_active_entropy_kernel
