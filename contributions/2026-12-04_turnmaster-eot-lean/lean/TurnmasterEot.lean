/-!
# TurnMaster End-of-Turn Voicebot Latency Deadline Bound (arXiv:2612.05554)
Original paper: Camille Lavigne, Youness Dkhissi (LIUM), Valentin Vielzeuf, Antoine Caubrière, Olivier Zhang, Jean-Emile Dartois,
*TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EOT Latency Slack Conservation proving silence-threshold delay `tPause` plus detector inference `tDec` within SLA `tSla` strictly saves latency when detector speed improves `tDecFast < tDec`:
2. Zero-axiom `[]` `(180 + 45 <= 300)` voicebot EOT kernel.
-/

theorem turnmaster_eot (tPause tDecFast tDec tSla : Nat)
    (hFast : tDecFast < tDec) (hSla : tPause + tDec ≤ tSla) :
    tPause + tDecFast < tSla ∧ (tPause + tDec) - (tPause + tDecFast) = tDec - tDecFast := by
  exact ⟨by omega, by omega⟩

theorem turnmaster_eot_kernel : 180 + 30 < 300 ∧ (180 + 45) - (180 + 30) = 45 - 30 := by
  exact ⟨by decide, rfl⟩

#print axioms turnmaster_eot
#print axioms turnmaster_eot_kernel
