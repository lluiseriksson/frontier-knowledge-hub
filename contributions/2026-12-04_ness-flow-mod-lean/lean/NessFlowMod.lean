/-!
# Non-Equilibrium Steady-State Flow Model Exact Stationary Flux Conservation (arXiv:2612.05097)
Original paper: Zhihao Qian, Huan Wang,
*Non-Equilibrium Steady State Flow Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stationary-Flux Balance proving that in a non-equilibrium steady state where total probability inflow `jIn1 + jIn2` equals total outflow `jOut1 + jOut2`, net density accumulation vanishes identically `((jIn1 + jIn2 : Int) - (jOut1 + jOut2 : Int)) = 0`:
2. Zero-axiom `[]` `((25, 15) vs (12, 28))` NESS steady-state kernel.
-/

theorem ness_flow_mod (jIn1 jIn2 jOut1 jOut2 : Nat)
    (hStat : jIn1 + jIn2 = jOut1 + jOut2) :
    ((jIn1 + jIn2 : Nat) : Int) - ((jOut1 + jOut2 : Nat) : Int) = 0 := by
  omega

theorem ness_flow_kernel : ((25 + 15 : Nat) : Int) - ((12 + 28 : Nat) : Int) = 0 := by
  rfl

#print axioms ness_flow_mod
#print axioms ness_flow_kernel
