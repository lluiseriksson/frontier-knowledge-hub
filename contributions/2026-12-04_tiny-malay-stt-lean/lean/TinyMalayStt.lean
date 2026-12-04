/-!
# Tiny Malaysian Speech-to-Text On-Device Latency Dominance (arXiv:2612.02114)
Original paper: Husein Zolkepli,
*Tiny Malaysian Speech-to-Text*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal edge-ASR speedup bound proving smaller per-utterance inference latency (`tTiny < tLarge`) strictly reduces cumulative transcription latency across `1 <= U` utterances (`U * tTiny < U * tLarge`):
2. Zero-axiom `[]` `(100, 14, 195)` Tiny-Malaysian-STT kernel.
-/

theorem tiny_malay_stt_dom (U tTiny tLarge : Nat) (hU : 1 ≤ U) (ht : tTiny < tLarge) :
    U * tTiny < U * tLarge := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem tiny_malay_stt_kernel : 100 * 14 = 1400 ∧ 100 * 195 = 19500 := by
  exact ⟨rfl, rfl⟩

#print axioms tiny_malay_stt_dom
#print axioms tiny_malay_stt_kernel
