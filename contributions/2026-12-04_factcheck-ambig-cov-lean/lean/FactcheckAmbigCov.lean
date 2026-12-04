/-!
# Ambiguity-Aware Fact-Checking Label Partition Bound (arXiv:2612.00503)
Original paper: Sukanya Krishna, Dorsaf Sallami, Maimuna S. Majumder, Finale Doshi-Velez, Jean-Francois Godbout, Reihaneh Rabbany,
*Fact-Checking Evaluation Must be Ambiguity-Aware*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ambiguity-Aware Partition Bound proving nonzero ambiguous claims `nAmbig >= 1` under `nTrue + nFalse + nAmbig = tot` enforce `nTrue + nFalse < tot`:
2. Zero-axiom `[]` `(40, 35, 25, 100)` ambiguity-factcheck kernel.
-/

theorem factcheck_ambig_cov (nTrue nFalse nAmbig tot : Nat)
    (hTot : nTrue + nFalse + nAmbig = tot) (hA : 1 ≤ nAmbig) :
    nTrue + nFalse < tot := by
  omega

theorem factcheck_ambig_kernel : 40 + 35 + 25 = 100 ∧ 40 + 35 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms factcheck_ambig_cov
#print axioms factcheck_ambig_kernel
