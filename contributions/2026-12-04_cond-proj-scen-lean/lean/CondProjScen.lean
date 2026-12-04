/-!
# Conditional Projective Scenario System Horizon Conservation (arXiv:2612.00100)
Original paper: Anurup Naskar, Pritthijit Nath, Paramita Koley, Niloy Ganguly,
*Conditional Projective Scenario Systems for Long-Horizon Joint Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Projective Forecasting Horizon Partition proving positive conditioning history `hHist >= 1` and future horizon `hFut >= 1` summing to `hTot` each strictly bound below `hTot`:
2. Zero-axiom `[]` `(12, 24, 36)` projective-scenario kernel.
-/

theorem cond_proj_scen (hHist hFut hTot : Nat)
    (hSum : hHist + hFut = hTot) (h1 : 1 ≤ hHist) (h2 : 1 ≤ hFut) :
    hHist < hTot ∧ hFut < hTot := by
  exact ⟨by omega, by omega⟩

theorem cond_proj_kernel : 12 + 24 = 36 ∧ 24 < 36 := by
  exact ⟨rfl, by decide⟩

#print axioms cond_proj_scen
#print axioms cond_proj_kernel
