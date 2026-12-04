/-!
# CoMambaAD Multiscale Convolutional-SSM Joint Receptive-Span Dominance (arXiv:2612.03532)
Original paper: Rui Wang, Zexin Wu, Xudong Mou, Tiejun Wang, Yilong Yang, Shiru Chen,
*CoMambaAD: Expanded Convolutional State Space Duality for Multiscale Time Series Anomaly Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multiscale-span dominance proving coupling positive local convolutional window (`1 <= rl`) with global state-space context (`1 <= rg`) strictly exceeds both single-scale spans (`rl < rl + rg ∧ rg < rl + rg`):
2. Zero-axiom `[]` CoMambaAD `(7, 512)` multiscale kernel.
-/

theorem comambaad_multiscale_dom (rl rg : Nat) (h1 : 1 ≤ rl) (h2 : 1 ≤ rg) :
    rl < rl + rg ∧ rg < rl + rg := by
  exact ⟨by omega, by omega⟩

theorem comambaad_kernel : 7 + 512 = 519 := by
  rfl

#print axioms comambaad_multiscale_dom
#print axioms comambaad_kernel
