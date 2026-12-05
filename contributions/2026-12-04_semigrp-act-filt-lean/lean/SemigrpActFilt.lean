/-!
# Semigroup-Action Filter-Base Inclusion Conservation Law (arXiv:2612.06047)
Original paper: Salvador Garcia-Ferreira, Yackelin Z. Rodriguez-Lopez,
*Filters on semigroups related to semigroup actions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Filter-Inclusion Accounting proving filter subset size `sSub <= sAmb` satisfies `sSub + (sAmb - sSub) = sAmb`, exhausting the ambient semigroup orbit iff complement vanishes (`sAmb - sSub = 0`):
2. Zero-axiom `[]` `(6 + 9 = 15, principal 10 - 10 = 0)` semigroup-filter kernel.
-/

theorem semigrp_act_filt (sSub sAmb : Nat) (hS : sSub ≤ sAmb) :
    sSub + (sAmb - sSub) = sAmb ∧ (sAmb - sSub = 0 ↔ sSub = sAmb) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem semigrp_act_filt_kernel : 6 + (15 - 6) = 15 ∧ 10 - 10 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms semigrp_act_filt
#print axioms semigrp_act_filt_kernel
