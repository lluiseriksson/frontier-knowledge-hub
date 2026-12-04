/-!
# Underwater Continuum-Robot Reduced-Order FSI Cubic-Solver Speedup Bound (arXiv:2612.05400)
Original paper: Zhenye Luo, Siyi Ma, Fangju Yang, Yuhao Wang, Cesare Stefanini, Ke Wu,
*A Residual-Stabilized Reduced-Order Newtonian FSI Framework for Underwater Tendon-Driven Continuum Robots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ROM Dense-Linear-Solve Speedup proving reducing FSI degrees of freedom `dRom < dFsi` strictly shrinks both quadratic matrix-vector cost `dRom * dRom < dFsi * dFsi` and cubic Newton-solve cost `dRom * dRom * dRom < dFsi * dFsi * dFsi`:
2. Zero-axiom `[]` `(dRom = 12, dFsi = 120)` tendon-FSI ROM kernel.
-/

theorem tendon_fsi_rom (dRom dFsi : Nat) (hRed : dRom < dFsi) :
    dRom * dRom < dFsi * dFsi ∧ dRom * dRom * dRom < dFsi * dFsi * dFsi := by
  have hSq : dRom * dRom < dFsi * dFsi := by
    have h1 : dRom * dRom ≤ dRom * dFsi := Nat.mul_le_mul_left dRom (by omega)
    have h2 : dRom * dFsi < dFsi * dFsi := Nat.mul_lt_mul_of_pos_right hRed (by omega)
    exact Nat.lt_of_le_of_lt h1 h2
  have hCb : dRom * dRom * dRom < dFsi * dFsi * dFsi := by
    have h1 : dRom * dRom * dRom ≤ dRom * dRom * dFsi := Nat.mul_le_mul_left (dRom * dRom) (by omega)
    have h2 : dRom * dRom * dFsi < dFsi * dFsi * dFsi := Nat.mul_lt_mul_of_pos_right hSq (by omega)
    exact Nat.lt_of_le_of_lt h1 h2
  exact ⟨hSq, hCb⟩

theorem tendon_fsi_kernel : 12 * 12 * 12 < 120 * 120 * 120 := by
  decide

#print axioms tendon_fsi_rom
#print axioms tendon_fsi_kernel
