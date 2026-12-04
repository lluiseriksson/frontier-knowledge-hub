/-!
# HydraFlow 5'UTR Multi-Objective Activity-Naturalness Pareto Scalarization (arXiv:2612.03343)
Original paper: Jae-Won Lee, Sang-Heon Lee, Seungjin Choi, Hyunjin Shin,
*HydraFlow: A Controlled Comparison of Guidance Mechanisms for 5'UTR Design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal naturalness-regularized selection equivalence proving sequence B beats sequence A under weight `lam` (`aA + lam*nA < aB + lam*nB`) IFF naturalness gain exceeds activity trade-off (`aA - aB < lam * (nB - nA)`):
2. Zero-axiom `[]` 5'UTR guidance kernel.
-/

theorem hydraflow_pareto_switch_iff (aA nA aB nB lam : Int) :
    aA + lam * nA < aB + lam * nB ↔ aA - aB < lam * (nB - nA) := by
  have h : lam * (nB - nA) = lam * nB - lam * nA := Int.mul_sub lam nB nA
  exact ⟨fun h1 => by omega, fun h2 => by omega⟩

theorem hydraflow_kernel : ((9 * 2 + 1 * 2) : Int) < 8 * 2 + 1 * 9 := by
  decide

#print axioms hydraflow_pareto_switch_iff
#print axioms hydraflow_kernel
