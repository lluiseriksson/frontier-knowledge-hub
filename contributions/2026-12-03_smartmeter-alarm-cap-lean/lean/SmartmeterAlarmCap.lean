/-!
# Smart-Meter Anomaly Screening under Domain Shift: Top-`K` Alarm-Budget Cap (arXiv:2612.02260)
Original paper: Fahimeh Orvati Nia,
*Smart-Meter Anomaly Detection Under Domain Shift: Ranking Quality Versus Alarm Burden*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal top-`K` operator-alarm-budget theorem (`TP + FP = K`, `TP + FN = P`):
   proves `TP <= min K P` unconditionally, AND improving ranking at fixed alarm budget `K`
   (`TP1 < TP2` with `TP2 + FP2 = K`) strictly reduces false-alarm burden `FP2 < FP1`!
2. Zero-axiom `[]` `(K = 50 alarms, P = 30 anomalies: TP 10 -> 25 cuts false alarms 40 -> 25)` kernel.
-/

theorem smartmeter_topk_alarm_budget_universal (K P TP1 FP1 FN1 TP2 FP2 : Nat)
    (h1 : TP1 + FP1 = K) (hP : TP1 + FN1 = P) (h2 : TP2 + FP2 = K) (himp : TP1 < TP2) :
    TP1 ≤ min K P ∧ FP2 < FP1 :=
  ⟨by omega, by omega⟩

theorem smartmeter_alarm_cap_kernel :
    (25 ≤ min 50 30) ∧ (50 - 25 < 50 - 10) :=
  ⟨by decide, by decide⟩

#print axioms smartmeter_topk_alarm_budget_universal
#print axioms smartmeter_alarm_cap_kernel
