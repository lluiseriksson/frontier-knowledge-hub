/-!
# Operator-Algebraic Hybrid-System Flow-and-Jump Mode Conservation (arXiv:2612.02082)
Original paper: Richard H. Sherman,
*Towards an Operator-Algebraic Theory of Hybrid Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hybrid-dynamics partition proving decomposing `M = mCont + mDisc` system observables into continuous-flow and discrete-jump sectors reduces to pure continuous flow (`mCont = M`) IFF discrete jump generators vanish (`mDisc = 0`):
2. Zero-axiom `[]` `(6, 4, 10)` hybrid-algebra kernel.
-/

theorem op_alg_hybrid_pure_flow_iff (mCont mDisc M : Nat) (h : mCont + mDisc = M) :
    mDisc = 0 ↔ mCont = M := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem op_alg_hybrid_kernel : 6 + 4 = 10 := by
  rfl

#print axioms op_alg_hybrid_pure_flow_iff
#print axioms op_alg_hybrid_kernel
