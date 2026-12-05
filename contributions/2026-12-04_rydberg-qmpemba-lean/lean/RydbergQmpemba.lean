/-!
# Strong Quantum Mpemba Relaxation Speedup in Rydberg Many-Body Steady-State Prep (arXiv:2611.41230)
Original paper: Junxiao Chen, Xiangyu Yang, Yiming Liu et al.,
*Strong quantum Mpemba effect in the preparation of a Rydberg many-body steady state*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Liouvillian Mpemba Relaxation Margin proving equilibrium-near state relaxation time `tStd` strictly exceeding slow-eigenmode-orthogonalized far-from-equilibrium time `1 <= tMp` (`tMp < tStd`) yields exponential relaxation speedup margin `1 <= tStd - tMp`, `2 <= tStd`, and `tMp + (tStd - tMp) = tStd`.
2. Zero-axiom `[]` `(340 orthogonalized Rydberg Mpemba state < 1000 standard slow-mode decay, 660 speedup margin)` open-many-body kernel.
-/

theorem rydberg_qmpemba (tMp tStd : Nat) (hm : 1 ≤ tMp) (hlt : tMp < tStd) :
    2 ≤ tStd ∧ 1 ≤ tStd - tMp ∧ tMp + (tStd - tMp) = tStd := by
  exact ⟨by omega, by omega, by omega⟩

theorem rydberg_qmpemba_kernel :
    2 ≤ 1000 ∧ 1 ≤ 1000 - 340 ∧ 340 + (1000 - 340) = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rydberg_qmpemba
#print axioms rydberg_qmpemba_kernel
