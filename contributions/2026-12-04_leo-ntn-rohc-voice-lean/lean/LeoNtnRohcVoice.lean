/-!
# LEO NR-NTN VoIP Robust-Header-Compression Packet-Size Reduction (arXiv:2612.00312)
Original paper: Ashkan Moharrami, Halim Yanikomeroglu,
*Voice Call Capacity of LEO NR-NTN: Impact of Robust Header Compression and Semi-Persistent Scheduling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VoIP header-compression savings bound proving compressing IP/UDP/RTP overhead (`hRoHC < hFull`) strictly lowers total transmitted voice-packet size (`P + hRoHC < P + hFull`) by exact saving `hFull - hRoHC`:
2. Zero-axiom `[]` `(P=32, hRoHC=4, hFull=40)` (`36 < 72` bytes) LEO-NTN kernel.
-/

theorem leo_ntn_rohc_savings (P hRoHC hFull : Nat) (h : hRoHC < hFull) :
    P + hRoHC < P + hFull ∧ (P + hFull) - (P + hRoHC) = hFull - hRoHC := by
  exact ⟨by omega, by omega⟩

theorem leo_ntn_rohc_kernel : 32 + 4 = 36 ∧ 32 + 40 = 72 := by
  exact ⟨rfl, rfl⟩

#print axioms leo_ntn_rohc_savings
#print axioms leo_ntn_rohc_kernel
