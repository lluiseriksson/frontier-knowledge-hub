/-!
# Order-Sampled Model Comparison Forward-Reverse Position Balance Identity (arXiv:2612.04425)
Original paper: Ricardo Fitas,
*The Cost of Balance in Order-Sampled Model Comparisons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Order-Balance Imbalance Identity proving forward `(A, B)` and reverse `(B, A)` comparison counts `(nAB, nBA)` obey `min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA`, achieving exact order balance iff `nAB = nBA`.
2. Zero-axiom `[]` `(25 + 10 = 35, balanced 20 = 20)` order-sampled balance kernel.
-/

theorem ord_samp_bal (nAB nBA : Nat) :
    min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA ∧
    (Int.natAbs ((nAB : Int) - (nBA : Int)) = 0 ↔ nAB = nBA) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem ord_samp_bal_kernel :
    min 35 25 + Int.natAbs ((35 : Int) - (25 : Int)) = max 35 25 ∧
    Int.natAbs ((20 : Int) - (20 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms ord_samp_bal
#print axioms ord_samp_bal_kernel
