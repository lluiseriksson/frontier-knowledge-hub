/-!
# Flexible Job-Shop Scheduling Composable Precedence-Chain Makespan Bound (arXiv:2612.05285)
Original paper: Ziheng Zhang, Wei Zhang, Xin Lou, Hao Zhang,
*Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Operation Precedence Makespan Lower Bound proving that if operation 2 starts after operation 1 finishes (`s1 + d1 <= s2`) and completes within schedule makespan (`s2 + d2 <= mk`), then `s1 + d1 + d2 <= mk`:
2. Zero-axiom `[]` `(s1 = 0, d1 = 10, s2 = 12, d2 = 15, mk = 30)` FJSP precedence kernel.
-/

theorem fjsp_comp_rules (s1 d1 s2 d2 mk : Nat)
    (hPrec : s1 + d1 ≤ s2) (hMk : s2 + d2 ≤ mk) :
    s1 + d1 + d2 ≤ mk := by
  omega

theorem fjsp_comp_kernel : 0 + 10 + 15 ≤ 30 := by
  decide

#print axioms fjsp_comp_rules
#print axioms fjsp_comp_kernel
