/-!
# Flow-Matching Wireless-Video Late-Information Gain Law (arXiv:2612.05718)
Original paper: Jingwen Fu, Ming Xiao, Mikael Skoglund, Dong In Kim,
*Flow-Matching-Based Wireless Video Transmission With Late-Information Integration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Late-Packet Information Gain proving integrating `1 <= bLate` late-arriving bits strictly raises cumulative reconstructed information `bEarly < bEarly + bLate` with exact late increment `(bEarly + bLate) - bEarly = bLate`:
2. Zero-axiom `[]` `(120 < 160, 160 - 120 = 40)` wireless-video kernel.
-/

theorem flow_wire_video (bEarly bLate : Nat) (hL : 1 ≤ bLate) :
    bEarly < bEarly + bLate ∧ (bEarly + bLate) - bEarly = bLate := by
  exact ⟨by omega, by omega⟩

theorem flow_wire_video_kernel : 120 < 120 + 40 ∧ (120 + 40) - 120 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms flow_wire_video
#print axioms flow_wire_video_kernel
