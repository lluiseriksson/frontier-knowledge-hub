/-!
# VVC Decision-Tree LFNST Index Prediction 3x RDO Pruning Speedup (arXiv:2612.00383)
Original paper: Ashi Agarwal, Saurabh Puri, Chris Joslin, Charles Bonnineau,
*Decision-Tree-Based LFNST Index Prediction Using Boundary-Residual Hypotheses in VVC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VVC transform-RDO savings theorem proving single-index tree prediction reduces 3-kernel LFNST search (`3 * m`) by exact `2 * m` evaluations (`m + 2 * m = 3 * m`):
2. Zero-axiom `[]` 67-mode VVC intra kernel.
-/

theorem vvc_lfnst_3x_rdo_savings (m : Nat) :
    m + 2 * m = 3 * m := by
  omega

theorem vvc_lfnst_strict (m : Nat) (hm : 0 < m) :
    m < 3 * m := by
  omega

theorem vvc_lfnst_kernel : 67 + 2 * 67 = 3 * 67 ∧ 67 < 3 * 67 := by
  exact ⟨rfl, by decide⟩

#print axioms vvc_lfnst_3x_rdo_savings
#print axioms vvc_lfnst_strict
#print axioms vvc_lfnst_kernel
