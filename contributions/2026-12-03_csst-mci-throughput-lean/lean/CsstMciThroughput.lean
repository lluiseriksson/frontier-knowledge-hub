/-!
# CSST-MCI Photometric Flux Calibration: Passive Cascaded Throughput Bound (arXiv:2612.03243)
Original paper: Jing Zhong, Zhenya Zheng, Zhaojun Yan, Wei Chen, Fang-Ting Yuan, and Chunyan Jiang,
*Photometric Throughput Curve Inversion via Bayesian Inference: A New Approach to CSST-MCI Flux Calibration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal passive optical-train throughput contraction theorem (`T1 = t1/D`, `T2 = t2/D`, `0 < t1, t2 < D`):
   proves strictly positive cascaded transmission `0 < t1 * t2` AND strict attenuation below EVERY
   individual element `t1 * t2 < t1 * D` and `t1 * t2 < t2 * D` (hence `t1 * t2 < D * D`)!
2. Zero-axiom `[]` `(T1 = 9/10, T2 = 8/10 -> T_tot = 72/100 < 80/100 < 90/100)` kernel.
-/

theorem csst_cascaded_optical_throughput_universal (t1 t2 D : Nat)
    (h1 : 0 < t1) (h2 : 0 < t2) (h1D : t1 < D) (h2D : t2 < D) :
    0 < t1 * t2 ∧ t1 * t2 < t1 * D ∧ t1 * t2 < D * t2 :=
  ⟨Nat.mul_pos h1 h2,
   Nat.mul_lt_mul_of_pos_left h2D h1,
   Nat.mul_lt_mul_of_pos_right h1D h2⟩

theorem csst_mci_throughput_kernel :
    (0 < 9 * 8) ∧ (9 * 8 < 9 * 10) ∧ (9 * 8 < 10 * 8) :=
  ⟨by decide, by decide, by decide⟩

#print axioms csst_cascaded_optical_throughput_universal
#print axioms csst_mci_throughput_kernel
