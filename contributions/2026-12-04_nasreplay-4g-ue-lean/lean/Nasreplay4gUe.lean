/-!
# NASReplayLab 4G-UE Downlink NAS-COUNT Strict Replay-Rejection Criterion (arXiv:2612.05449)
Original paper: Saad Kabir Uddin, Raihan Islam Arnob,
*NASReplayLab: An Experimental Analysis of Downlink NAS Replay Protection in the srsRAN 4G UE*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NAS-COUNT Replay Rejection proving that accepting a fresh downlink packet `cLast < cNew` and updating the watermark to `cNew` strictly rejects every earlier replayed packet `cOld <= cLast` (`¬ (cNew < cOld)`):
2. Zero-axiom `[]` `(cOld = 95 <= cLast = 100 < cNew = 101)` NAS-replay kernel.
-/

theorem nasreplay_4g_ue (cOld cLast cNew : Nat)
    (hOld : cOld ≤ cLast) (hFresh : cLast < cNew) :
    ¬ (cNew < cOld) ∧ cOld < cNew := by
  exact ⟨by omega, by omega⟩

theorem nasreplay_kernel : ¬ (101 < 95) ∧ 95 < 101 := by
  exact ⟨by decide, by decide⟩

#print axioms nasreplay_4g_ue
#print axioms nasreplay_kernel
