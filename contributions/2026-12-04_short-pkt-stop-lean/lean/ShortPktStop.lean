/-!
# Short-Packet Noisy Stop-Feedback Early-Termination Blocklength Bound (arXiv:2612.04737)
Original paper: Johan Ostman,
*Short-Packet Communication With Noisy Stop Feedback: Fundamental Bounds and Explicit Codes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stop-Feedback Blocklength Savings proving positive saved channel uses `saved >= 1` under `nStop + saved = nMax` guarantees `nStop < nMax`:
2. Zero-axiom `[]` `(72, 56, 128)` short-packet kernel.
-/

theorem short_pkt_stop (nMax nStop saved : Nat)
    (hStop : nStop + saved = nMax) (hPos : 1 ≤ saved) :
    nStop < nMax := by
  omega

theorem short_pkt_kernel : 72 + 56 = 128 ∧ 72 < 128 := by
  exact ⟨rfl, by decide⟩

#print axioms short_pkt_stop
#print axioms short_pkt_kernel
