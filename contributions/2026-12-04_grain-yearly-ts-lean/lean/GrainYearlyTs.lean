/-!
# GRAIN Yearly Forecasting Specialized-vs-Generalist Error Dominance Bound (arXiv:2612.05032)
Original paper: Xueying Long, Che-Yu Wu, Angus Dempster, Daniel F. Schmidt, Christoph Bergmeir,
*The Price of Generality in Time Series Foundation Models: GRAIN for Yearly Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Price-of-Generality Error Bound proving that when generalist excess error `price >= 1` (`eGrain + price = eGen`) holds across `nSer >= 1` yearly series, aggregate error strictly favors GRAIN `nSer * eGrain < nSer * eGen`:
2. Zero-axiom `[]` `(eGrain = 14, price = 7, eGen = 21, nSer = 10)` GRAIN yearly kernel.
-/

theorem grain_yearly_ts (eGrain price eGen nSer : Nat)
    (hGap : eGrain + price = eGen) (hPos : 1 ≤ price) (hS : 1 ≤ nSer) :
    eGrain < eGen ∧ nSer * eGrain < nSer * eGen := by
  have hLt : eGrain < eGen := by omega
  have hMul : nSer * eGrain < nSer * eGen := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem grain_yearly_kernel : 14 + 7 = 21 ∧ 10 * 14 < 10 * 21 := by
  exact ⟨rfl, by decide⟩

#print axioms grain_yearly_ts
#print axioms grain_yearly_kernel
