/-!
# SpecWAM Draft-and-Correct Real-Time World-Action Decoding Speedup Bound (arXiv:2612.05210)
Original paper: Yuye Li, Liulei Li, Ruoyu Qi, Guanghui Ren, Wei-Shi Zheng, Wenguan Wang,
*SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Draft-and-Correct Speedup Bound proving that for lookahead `k >= 2` with per-step draft cost `cD` and target verification cost `cV` satisfying `k * cD < (k - 1) * cV`, total speculative latency strictly beats autoregressive decoding `k * cD + cV < k * cV`:
2. Zero-axiom `[]` `(k = 8, cD = 2, cV = 40)` SpecWAM real-time kernel.
-/

theorem specwam_draft (k cD cV : Nat) (hK : 2 ≤ k) (hFast : k * cD < (k - 1) * cV) :
    k * cD + cV < k * cV := by
  have hSplit : k * cV = (k - 1) * cV + cV := by
    calc k * cV = ((k - 1) + 1) * cV := by rw [Nat.sub_add_cancel (by omega)]
      _ = (k - 1) * cV + 1 * cV := Nat.add_mul (k - 1) 1 cV
      _ = (k - 1) * cV + cV := by rw [Nat.one_mul]
  omega

theorem specwam_kernel : 8 * 2 + 40 < 8 * 40 := by
  decide

#print axioms specwam_draft
#print axioms specwam_kernel
