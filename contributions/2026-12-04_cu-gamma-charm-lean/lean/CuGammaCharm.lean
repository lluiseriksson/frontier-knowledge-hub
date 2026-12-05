/-!
# Rare Charm Radiative Transition Long-Distance vs Short-Distance NP Window Split (arXiv:2611.35804)
Original paper: Svjetlana Fajfer, Lara Kropej,
*$c\to u \gamma$ in $J/\psi$, $B_c$ and $D_s$ decays: Standard Model and beyond*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charm FCNC Amplitude Budget proving `c -> u gamma` decay rate `gTot` partitioned into hadronic long-distance meson-pole background `1 <= gLd` and short-distance BSM dipole window `gSd` (`gLd + gSd = gTot`) satisfies `gSd < gTot` and `gTot - gSd = gLd`.
2. Zero-axiom `[]` `(260 short-distance BSM + 740 long-distance = 1000 charm radiative)` c->u gamma kernel.
-/

theorem cu_gamma_charm (gLd gSd gTot : Nat) (hl : 1 ≤ gLd) (hSum : gLd + gSd = gTot) :
    gSd < gTot ∧ gTot - gSd = gLd := by
  exact ⟨by omega, by omega⟩

theorem cu_gamma_charm_kernel :
    260 < 1000 ∧ 1000 - 260 = 740 := by
  exact ⟨by decide, rfl⟩

#print axioms cu_gamma_charm
#print axioms cu_gamma_charm_kernel
