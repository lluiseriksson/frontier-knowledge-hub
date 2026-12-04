/-!
# MedDM-Bench Clinical Decision-Model Confusion-Matrix Conservation (arXiv:2612.05872)
Original paper: Yunhao Bai, Zhongwei Qiu, Guangyu Guo, Wenqi Zhong, Juntao Jiang, Qinji Yu, Tony C. W. Mok, Ling Zhang, Yan Wang,
*MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Clinical Confusion-Matrix Conservation proving correct decisions `tp + tn` plus diagnostic errors `fp + fn` exactly partition cohort size `n` (`(tp + tn) + (fp + fn) = n`) and `tp <= tp + fn`:
2. Zero-axiom `[]` `((42 + 45) + (8 + 5) = 100)` MedDM-Bench kernel.
-/

theorem meddm_bench (tp fp fn tn n : Nat) (hSum : tp + fp + fn + tn = n) :
    (tp + tn) + (fp + fn) = n ∧ tp ≤ tp + fn ∧ tp + tn ≤ n := by
  exact ⟨by omega, by omega, by omega⟩

theorem meddm_bench_kernel : (42 + 45) + (8 + 5) = 100 ∧ 42 ≤ 42 + 5 := by
  exact ⟨rfl, by decide⟩

#print axioms meddm_bench
#print axioms meddm_bench_kernel
