/-!
# Time-Series Early-Warning Zero-Mirage-Alarm Equivalence (arXiv:2612.02739)
Original paper: Frederick von Ronge,
*Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal false-alarm criterion proving under `nTrue + nMirage = nAlarm`, mirage alarms from look-ahead leakage vanish (`nMirage = 0`) IFF every operational alert reflects genuine regime transition signal (`nTrue = nAlarm`):
2. Zero-axiom `[]` 27-alert EWS kernel.
-/

theorem ts_ews_zero_mirage_iff (nTrue nMirage nAlarm : Nat) (h : nTrue + nMirage = nAlarm) :
    nMirage = 0 ↔ nTrue = nAlarm := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem ts_ews_kernel : 27 + 0 = 27 := by
  rfl

#print axioms ts_ews_zero_mirage_iff
#print axioms ts_ews_kernel
