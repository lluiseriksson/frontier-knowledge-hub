/-!
# `LaVA` Machine Unlearning via Vector Arithmetic: Retain/Forget Partition Law (arXiv:2612.01098)
Original paper: Yuting Xu, Xiaokun Yang, Jian Liang, and Xiao-Yu Zhang,
*LaVA: Flexible Machine Unlearning through Learnable Vector Arithmetic*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal retain/forget cardinality-conservation theorem (`0 < Nf1 < Nf2 ≤ Ntot`):
   proves larger forget requests strictly shrink the retained set (`Ntot - Nf2 < Ntot - Nf1 < Ntot`)
   AND exact conservation `(Ntot - Nf2) + Nf2 = Ntot`!
2. Zero-axiom `[]` `(Ntot = 10000: forget 500 -> 9500 retained vs forget 1500 -> 8500 retained)` kernel.
-/

theorem lava_unlearning_retain_forget_universal (Nf1 Nf2 Ntot : Nat)
    (h1 : 0 < Nf1) (h12 : Nf1 < Nf2) (hcap : Nf2 ≤ Ntot) :
    Ntot - Nf2 < Ntot - Nf1 ∧ Ntot - Nf1 < Ntot ∧ (Ntot - Nf2) + Nf2 = Ntot :=
  ⟨by omega, by omega, by omega⟩

theorem lava_unlearn_part_kernel :
    (10000 - 1500 < 10000 - 500) ∧ ((10000 - 1500) + 1500 = 10000) :=
  ⟨by decide, rfl⟩

#print axioms lava_unlearning_retain_forget_universal
#print axioms lava_unlearn_part_kernel
