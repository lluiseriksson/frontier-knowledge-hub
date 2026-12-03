/-!
# Electrolyte-Gated Transistors: Effective Gate Voltage Capacitive-Divider Theorem (arXiv:2612.03772)
Original paper: Keli Fabiana Seidel, Jéssica Nayara Patrzyk, Wesley Astudillo de Oliveira, and José Pedro Mansueto Serbena,
*Effective Gate Voltage as a Framework for Modeling Transient Charge Transport in Electrolyte-Gated Transistors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EDL capacitive-divider gating-efficiency theorem (`Veff / VG = Cedl / (Cedl + Cch)`):
   for channel capacitance `Cch > 0` and EDL capacitances `0 < C1 < C2`, proves cleared-denominator
   strict gating-efficiency gain `C1 * (C2 + Cch) < C2 * (C1 + Cch)` AND `C2 < C2 + Cch` (`Veff < VG`)!
2. Zero-axiom `[]` `(Cch = 1, C1 = 4 -> 4/5 < 19/20 at C2 = 19)` kernel.
-/

theorem egt_edl_capacitive_divider_universal (C1 C2 Cch : Nat)
    (_h1 : 0 < C1) (h12 : C1 < C2) (hch : 0 < Cch) :
    C1 * (C2 + Cch) < C2 * (C1 + Cch) ∧ C2 < C2 + Cch := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm C1 C2]
  have hlt : C1 * Cch < C2 * Cch := Nat.mul_lt_mul_of_pos_right h12 hch
  exact ⟨by omega, by omega⟩

theorem egt_eff_gate_volt_kernel :
    (4 * (19 + 1) < 19 * (4 + 1)) ∧ (19 < 19 + 1) :=
  ⟨by decide, by decide⟩

#print axioms egt_edl_capacitive_divider_universal
#print axioms egt_eff_gate_volt_kernel
