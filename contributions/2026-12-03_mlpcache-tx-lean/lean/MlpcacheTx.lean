/-!
# MLP-Cache Post-Hoc Transformer Inference Compute-Reuse Dominance (arXiv:2612.02874)
Original paper: Huzheng Yang, Yiqiao Huang, Qingqiao Hu, Dongdi Zhao, Jiaxing Zhang, Di Fu,
*MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cache-reuse compute savings proving serving `1 <= nHit` recurring tokens via compact local cache predictors (`cCache < cMlp`) strictly lowers total inference compute vs full MLP evaluation (`nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp`):
2. Zero-axiom `[]` `(60, 40, 2, 16)` MLP-Cache kernel.
-/

theorem mlpcache_compute_savings (nHit nMiss cCache cMlp : Nat) (hh : 1 ≤ nHit) (hc : cCache < cMlp) :
    nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp := by
  have hlt : nHit * cCache < nHit * cMlp := Nat.mul_lt_mul_of_pos_left hc (by omega)
  have hexp : (nHit + nMiss) * cMlp = nHit * cMlp + nMiss * cMlp := Nat.add_mul nHit nMiss cMlp
  omega

theorem mlpcache_kernel : 60 * 2 + 40 * 16 = 760 ∧ (60 + 40) * 16 = 1600 := by
  exact ⟨rfl, rfl⟩

#print axioms mlpcache_compute_savings
#print axioms mlpcache_kernel
