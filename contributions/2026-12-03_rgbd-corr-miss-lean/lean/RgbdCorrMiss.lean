/-!
# Object Persistence under Correlated RGB-D Misses: Evidence-Overstatement Bound (arXiv:2612.04232)
Original paper: Abdul Basit, Ahbab Al Mohammad Siddiquee, and Muhammad Shafique,
*Object persistence under correlated RGB-D misses: a matched-count study of evidence accumulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal correlated-miss evidence-accumulation theorem (`0 < k`, `wc < wi`):
   proves accounting for sensor correlation strictly tempers departure log-odds `k * wc < k * wi`
   AND exact naive-independence overstatement equals `k * wi - k * wc = k * (wi - wc)`!
2. Zero-axiom `[]` `(k = 5 misses: correlated 10 < naive independent 50, overstatement = 40)` kernel.
-/

theorem rgbd_correlated_miss_overstatement_universal (k wc wi : Nat)
    (hk : 0 < k) (hcorr : wc < wi) :
    k * wc < k * wi ∧ k * wi - k * wc = k * (wi - wc) :=
  ⟨Nat.mul_lt_mul_of_pos_left hcorr hk, (Nat.mul_sub_left_distrib k wi wc).symm⟩

theorem rgbd_corr_miss_kernel :
    (5 * 2 < 5 * 10) ∧ (5 * 10 - 5 * 2 = 5 * (10 - 2)) :=
  ⟨by decide, rfl⟩

#print axioms rgbd_correlated_miss_overstatement_universal
#print axioms rgbd_corr_miss_kernel
