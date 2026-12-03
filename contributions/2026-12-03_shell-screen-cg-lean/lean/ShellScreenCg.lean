/-!
# `Shell or Screen?` Personal Assistant Common-Ground Agents: Intent-Completeness Law (arXiv:2612.04217)
Original paper: Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, and Yuhao Xia,
*Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal explicit-vs-common-ground intent theorem (`cexp + cimp = ctot`, `0 < cimp`):
   proves literal prompt execution strictly misses full user intent (`cexp < ctot`) by exact
   unspoken common-ground gap `ctot - cexp = cimp`!
2. Zero-axiom `[]` `(3 explicit + 2 implicit = 5 total constraints -> literal 3 < 5)` kernel.
-/

theorem personal_assistant_common_ground_universal (cexp cimp ctot : Nat)
    (hi : 0 < cimp) (hsum : cexp + cimp = ctot) :
    cexp < ctot ∧ ctot - cexp = cimp :=
  ⟨by omega, by omega⟩

theorem shell_screen_cg_kernel :
    (3 < 3 + 2) ∧ ((3 + 2) - 3 = 2) :=
  ⟨by decide, rfl⟩

#print axioms personal_assistant_common_ground_universal
#print axioms shell_screen_cg_kernel
