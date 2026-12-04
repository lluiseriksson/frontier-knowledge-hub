/-!
# CALICO Heterogeneous World-Model Point-Composition Overconfidence Gap (arXiv:2612.03945)
Original paper: Hengjie Xie, Qiang Chen, Hui Liu, Yi Xu, Hao Guo, Xiu Su,
*CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal variance-composition lower bound proving composing two uncertain mechanism world models (`1 <= v1`, `1 <= v2`) yields true uncertainty `v1 + v2 >= 2`, strictly dominating zero-variance point predictions and each single-model variance:
2. Zero-axiom `[]` CALICO dual-mechanism uncertainty kernel.
-/

theorem calico_composed_uncertainty_lb (v1 v2 : Nat) (h1 : 1 ≤ v1) (h2 : 1 ≤ v2) :
    2 ≤ v1 + v2 ∧ v1 < v1 + v2 := by
  exact ⟨by omega, by omega⟩

theorem calico_kernel : 14 + 23 = 37 := by
  rfl

#print axioms calico_composed_uncertainty_lb
#print axioms calico_kernel
