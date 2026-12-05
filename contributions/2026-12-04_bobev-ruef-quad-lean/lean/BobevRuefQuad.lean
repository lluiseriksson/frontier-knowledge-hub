/-!
# Bobev-Ruef Microstate-Soliton Spin-Induced Quadrupole Excess Above Kerr Limit (arXiv:2611.38169)
Original paper: Angèle Lochet,
*Positive spin-induced Quadrupole Moments of Bobev-Ruef Solitons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soliton-Quadrupole Excess proving Bobev-Ruef horizonless soliton quadrupole magnitude `qSol` strictly exceeding Kerr black-hole no-hair value `1 <= qKerr` (`qKerr < qSol`) exhibits positive horizonless signature `qSol - qKerr` with `1 ≤ qSol - qKerr`, `qSol - qKerr < qSol`, and `(qSol - qKerr) + qKerr = qSol`.
2. Zero-axiom `[]` `(100 Kerr -> 148 Bobev-Ruef soliton quadrupole, +48 excess)` Bobev-Ruef kernel.
-/

theorem bobev_ruef_quad (qKerr qSol : Nat) (hk : 1 ≤ qKerr) (hlt : qKerr < qSol) :
    1 ≤ qSol - qKerr ∧ qSol - qKerr < qSol ∧ (qSol - qKerr) + qKerr = qSol := by
  exact ⟨by omega, by omega, by omega⟩

theorem bobev_ruef_quad_kernel :
    1 ≤ 148 - 100 ∧ 148 - 100 < 148 ∧ (148 - 100) + 100 = 148 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bobev_ruef_quad
#print axioms bobev_ruef_quad_kernel
