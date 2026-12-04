/-!
# IEEE 802.11mc Wi-Fi Fine-Time-Measurement RTT Turnaround-Cancellation Law (arXiv:2612.00110)
Original paper: Miguel Matey-Sanz, Sara Martín-Frechina, Juan Carlos Santamaría-Pedrón, Ignacio Miralles, Esther Dura, Jose M. Claver,
*UVIndoorLoc-RTT&RSSI: A New Multi-Scenario Dataset for Wi-Fi Fine Time Measurements Indoor Localization Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clock-offset-invariant FTM round-trip identity proving adding constant AP clock bias `b` to `(t2, t3)` leaves `RTT = (t4 - t1) - (t3 - t2)` strictly invariant on `Int`:
2. Zero-axiom `[]` `(1000, 1025, 1145, 1170 -> RTT=50)` Wi-Fi FTM kernel.
-/

theorem wifi_ftm_rtt_clock_inv (t1 t2 t3 t4 b : Int) :
    (t4 - t1) - ((t3 + b) - (t2 + b)) = (t4 - t1) - (t3 - t2) := by
  omega

theorem wifi_ftm_rtt_kernel : ((1170 : Int) - 1000) - (1145 - 1025) = 50 := by
  rfl

#print axioms wifi_ftm_rtt_clock_inv
#print axioms wifi_ftm_rtt_kernel
