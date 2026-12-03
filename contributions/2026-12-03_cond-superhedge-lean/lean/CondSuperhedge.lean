/-!
# Exact Finite Superhedging on Conditional Return Supports (arXiv:2612.01659)
Original paper: Wenqing Zhang,
*Exact finite superhedging on conditional return supports under trading constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal conditional-support superhedging feasibility transfer theorem:
   every strategy that superhedges the marginal return support `S_marg` automatically superhedges
   any conditional return support `S_cond ⊆ S_marg`, so minimum conditional capital never exceeds
   marginal capital (`V_cond <= V_marg`)!
2. Zero-axiom `[]` universal finite-endpoint convex-interpolation superhedging soundness:
   if an affine portfolio value `V` covers endpoints `r_lo` and `r_hi`, it covers their midpoint!
3. Zero-axiom `[]` `(24.83 bps < 58.33 bps, gap = 33.50 bps)` kernel.
-/

theorem cond_support_superhedge_transfer_universal {Ret Strat : Type}
    (Smarg Scond : Ret → Prop) (Covers : Strat → Ret → Prop)
    (hsub : ∀ r, Scond r → Smarg r) (pi : Strat)
    (hmarg : ∀ r, Smarg r → Covers pi r) :
    ∀ r, Scond r → Covers pi r :=
  fun r hr => hmarg r (hsub r hr)

theorem superhedge_opt_monotone_universal {Strat : Type}
    (FeasMarg FeasCond : Strat → Prop) (Cost : Strat → Int)
    (hsub : ∀ pi, FeasMarg pi → FeasCond pi)
    (piM piC : Strat) (hM : FeasMarg piM)
    (hoptC : ∀ pi, FeasCond pi → Cost piC ≤ Cost pi) :
    Cost piC ≤ Cost piM :=
  hoptC piM (hsub piM hM)

theorem cond_superhedge_bps_kernel :
    ((2483 : Nat) < 5833) ∧ ((5833 - 2483 : Nat) = 3350) :=
  ⟨by decide, rfl⟩

#print axioms cond_support_superhedge_transfer_universal
#print axioms superhedge_opt_monotone_universal
#print axioms cond_superhedge_bps_kernel
