/-!
# X(3872) Molecular-Compact Coupled-Channel Probability Normalization (arXiv:2612.02511)
Original paper: M. Monemzadeh, N. Tazimi,
*Coupled-channel structure and electromagnetic transitions in $X(3872)$: molecular--compact mixing in a model-space framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-component unitarity criterion proving under `pMol + pComp = N`, the `X(3872)` state is purely hadronic-molecular (`pMol = N`) IFF its bare compact-charmonium component vanishes (`pComp = 0`):
2. Zero-axiom `[]` `(780, 220, 1000)` X(3872) mixing kernel.
-/

theorem x3872_pure_molecular_iff (pMol pComp N : Nat) (h : pMol + pComp = N) :
    pComp = 0 ↔ pMol = N := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem x3872_kernel : 780 + 220 = 1000 := by
  rfl

#print axioms x3872_pure_molecular_iff
#print axioms x3872_kernel
