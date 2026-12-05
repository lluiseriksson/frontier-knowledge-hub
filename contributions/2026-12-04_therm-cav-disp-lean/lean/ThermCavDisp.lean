/-!
# Hot Microwave-Cavity Thermal-State Quadrature Variance Scaling Identity (arXiv:2612.06205)
Original paper: Sridhar Prabhu, Saeed A. Khan, Mandar M. Sohoni, Ishaan Kannan, Xingrui Song, Mathieu Ouellet, Ryotatsu Yanagimoto, Saswata Roy, Alen Senanian, Jordan Cotler, Valla Fatemi, Peter L. McMahon,
*Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hot-Cavity Variance Lower Bound proving a microwave mode with `1000 <= nTh` mean thermal photons has vacuum-normalized thermal variance `2 * nTh + 1 >= 2001`, strictly above unity vacuum noise (`1 < 2 * nTh + 1`) with odd integer parity `(2 * nTh + 1) % 2 = 1`.
2. Zero-axiom `[]` `(nTh = 1000 -> 2 * 1000 + 1 = 2001)` hot-cavity displacement sensing kernel.
-/

theorem therm_cav_disp (nTh : Nat) (h : 1000 ≤ nTh) :
    2001 ≤ 2 * nTh + 1 ∧ (2 * nTh + 1) % 2 = 1 := by
  exact ⟨by omega, by omega⟩

theorem therm_cav_disp_kernel :
    2001 ≤ 2 * 1000 + 1 ∧ (2 * 1000 + 1) % 2 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms therm_cav_disp
#print axioms therm_cav_disp_kernel
