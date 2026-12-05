/-!
# Nocturnal Actigraphy Rest-vs-Wakefulness Sleep-Efficiency Budget (arXiv:2612.05808)
Original paper: Minjun Park,
*Nocturnal Rest-to-Activity Transition Dynamics and Depressive Symptoms in NHANES 2013-2014*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nocturnal Epoch Partition proving nocturnal rest minutes `tRest` dominating fragmented active awakenings `1 <= tAct < tRest` inside `tRest + tAct = tNight` guarantee `1 <= tRest - tAct` and exact total conservation `tRest + (tNight - tRest) = tNight`.
2. Zero-axiom `[]` `(410 rest + 70 active = 480 min)` nocturnal rest-activity kernel.
-/

theorem noct_rest_act (tNight tRest tAct : Nat) (hS : tRest + tAct = tNight) (hA : 1 ≤ tAct) (hM : tAct < tRest) :
    1 ≤ tRest - tAct ∧ tRest < tNight ∧ tRest + (tNight - tRest) = tNight := by
  exact ⟨by omega, by omega, by omega⟩

theorem noct_rest_act_kernel :
    1 ≤ 410 - 70 ∧ 410 < 480 ∧ 410 + (480 - 410) = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noct_rest_act
#print axioms noct_rest_act_kernel
