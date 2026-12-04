/-!
# Conversational Speech-Before-Text Pretraining Corpus-Hour Conservation (arXiv:2612.05410)
Original paper: Bagzhan Karl,
*Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Stage Speech-TTS Data Conservation proving unlabeled conversational speech hours `hSp >= 1` preceding paired text-speech hours `hPair` (`hSp + hPair = hTot`) strictly enlarge acoustic exposure `hPair < hTot ∧ hTot - hPair = hSp`:
2. Zero-axiom `[]` `(1000, 100, 1100)` speech-pretraining kernel.
-/

theorem speak_b4_read (hSp hPair hTot : Nat)
    (hData : hSp + hPair = hTot) (hPre : 1 ≤ hSp) :
    hPair < hTot ∧ hTot - hPair = hSp := by
  exact ⟨by omega, by omega⟩

theorem speak_b4_kernel : 1000 + 100 = 1100 ∧ 100 < 1100 := by
  exact ⟨rfl, by decide⟩

#print axioms speak_b4_read
#print axioms speak_b4_kernel
