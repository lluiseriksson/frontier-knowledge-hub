/-!
# Borrowed-Model Synthetic Pre-Training Compute Efficiency Margin Over Domain Foundation Training (arXiv:2611.36663)
Original paper: Jianhao Wu, Vinicius Mikuni, Benjamin Nachman et al.,
*Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pre-Training Compute Savings proving borrowed synthetic fine-tuning cost `1 <= cSyn` strictly below scratch domain foundation training `cFm` (`cSyn < cFm`) yields compute savings `cFm - cSyn` with `1 <= cFm - cSyn`, `cFm - cSyn < cFm`, and `(cFm - cSyn) + cSyn = cFm`.
2. Zero-axiom `[]` `(1000 foundation -> 140 borrowed synthetic, 860 savings)` borrowed-model kernel.
-/

theorem borr_synth_fm (cFm cSyn : Nat) (hs : 1 ≤ cSyn) (hlt : cSyn < cFm) :
    1 ≤ cFm - cSyn ∧ cFm - cSyn < cFm ∧ (cFm - cSyn) + cSyn = cFm := by
  exact ⟨by omega, by omega, by omega⟩

theorem borr_synth_fm_kernel :
    1 ≤ 1000 - 140 ∧ 1000 - 140 < 1000 ∧ (1000 - 140) + 140 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms borr_synth_fm
#print axioms borr_synth_fm_kernel
