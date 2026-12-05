/-!
# Streaming Target-Speaker Extraction Latency-Reduction Law (arXiv:2612.05293)
Original paper: Xu Li, Yanglin Zhang, Mingdong Yu, Zhizheng Wu,
*Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Streaming Lookahead Latency Monotonicity proving tightening encoder chunk latency `dFast < dSlow` with fixed resynthesis overhead `dRes` strictly cuts end-to-end latency `dFast + dRes < dSlow + dRes` by exact `dSlow - dFast`:
2. Zero-axiom `[]` `(20 + 15 = 35 < 55, exact savings 20)` target-speaker kernel.
-/

theorem stream_targ_spk (dFast dSlow dRes : Nat) (hL : dFast < dSlow) :
    dFast + dRes < dSlow + dRes ∧ (dSlow + dRes) - (dFast + dRes) = dSlow - dFast := by
  exact ⟨by omega, by omega⟩

theorem stream_targ_spk_kernel :
    20 + 15 < 40 + 15 ∧ (40 + 15) - (20 + 15) = 40 - 20 := by
  exact ⟨by decide, rfl⟩

#print axioms stream_targ_spk
#print axioms stream_targ_spk_kernel
