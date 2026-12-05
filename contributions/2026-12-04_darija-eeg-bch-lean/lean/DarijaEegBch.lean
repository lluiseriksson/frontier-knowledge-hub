/-!
# DarijaEEG Multi-Channel Speech-Corpus Sample-Volume Conservation (arXiv:2612.06184)
Original paper: Sanae Belfrouh, Fatima Zahra Salmam, Rahhal Errattahi, Owais Mujtaba Khanday, Mohamed Baha Ben Ticha, Marc Ouellet, Jose A. Gonzalez-Lopez,
*DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EEG Recording-Volume Monotonicity proving increasing recording duration `d1 < d2` across `ch >= 1` electrodes at sampling rate `fs >= 1` strictly grows sample count `(ch * fs) * d1 < (ch * fs) * d2`:
2. Zero-axiom `[]` `(32 * 250 * 10 = 80000 < 160000 = 32 * 250 * 20)` DarijaEEG kernel.
-/

theorem darija_eeg_bch (ch fs d1 d2 : Nat) (hC : 1 ≤ ch) (hF : 1 ≤ fs) (hD : d1 < d2) :
    (ch * fs) * d1 < (ch * fs) * d2 := by
  have hPos : 0 < ch * fs := Nat.mul_pos (by omega) (by omega)
  exact Nat.mul_lt_mul_of_pos_left hD hPos

theorem darija_eeg_bch_kernel : (32 * 250) * 10 < (32 * 250) * 20 ∧ (32 * 250) * 10 = 80000 := by
  exact ⟨by decide, rfl⟩

#print axioms darija_eeg_bch
#print axioms darija_eeg_bch_kernel
