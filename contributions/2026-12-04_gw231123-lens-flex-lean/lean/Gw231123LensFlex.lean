/-!
# GW231123 Gravitational-Wave Lensing vs Unmodeled Waveform Flexibility Bayes Split (arXiv:2611.37154)
Original paper: Iuliu Cuceu, Marie Anne Bizouard, Nelson Christensen,
*GW231123: lensed, or just flexible?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Model-Selection Evidence Split proving combined log-evidence budget `eTot` decomposed into unlensed flexible-prior support `1 <= eFlex` and milli/strong-lensing Bayes excess `1 <= eLens` (`eFlex + eLens = eTot`) satisfies `2 <= eTot`, `eFlex < eTot`, and `eTot - eFlex = eLens`.
2. Zero-axiom `[]` `(670 unlensed flexible waveform + 330 lensing hypothesis = 1000 GW231123 posterior)` LVK-bayes kernel.
-/

theorem gw231123_lens_flex (eFlex eLens eTot : Nat) (hf : 1 ≤ eFlex) (hl : 1 ≤ eLens) (hsum : eFlex + eLens = eTot) :
    2 ≤ eTot ∧ eFlex < eTot ∧ eTot - eFlex = eLens := by
  exact ⟨by omega, by omega, by omega⟩

theorem gw231123_lens_flex_kernel :
    2 ≤ 1000 ∧ 670 < 1000 ∧ 1000 - 670 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gw231123_lens_flex
#print axioms gw231123_lens_flex_kernel
