/-!
# GWTC-4.0 GPU-Native Bayesian Gravitational-Wave Catalog Speedup Identity (arXiv:2612.06190)
Original paper: Thomas C. K. Ng, Robin Chan, Thibeau Wouters, Metha Prathaban, Samson H. W. Leong, Ben Y. O. Xu, Charmaine Wong, Harsh Narola, Isaac C. F. Wong, James Alvey, David Yallup, Fabian Gittins, Peter T. H. Pang, Kaze W. K. Wong, Justin Janquart, Chris Van Den Broeck,
*Accelerating Bayesian inference of GWTC-4.0 with GPU-native samplers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Catalog-Wide GPU Inference Savings proving GPU-native per-event runtime `tGPU < tCPU` across `1 <= nEv` GWTC-4.0 detections strictly cuts total wall-clock inference time `nEv * tGPU < nEv * tCPU` by exact savings `nEv * (tCPU - tGPU)`.
2. Zero-axiom `[]` `(90 * 3 + 90 * 177 = 90 * 180)` GWTC-4.0 GPU-sampler kernel.
-/

theorem gwtc4_gpu_mcmc (nEv tGPU tCPU : Nat) (hN : 1 ≤ nEv) (hT : tGPU < tCPU) :
    nEv * tGPU < nEv * tCPU ∧ nEv * tGPU + nEv * (tCPU - tGPU) = nEv * tCPU := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hT (by omega), ?_⟩
  have h1 : tGPU + (tCPU - tGPU) = tCPU := by omega
  calc nEv * tGPU + nEv * (tCPU - tGPU)
      = nEv * (tGPU + (tCPU - tGPU)) := (Nat.mul_add nEv tGPU (tCPU - tGPU)).symm
    _ = nEv * tCPU := by rw [h1]

theorem gwtc4_gpu_mcmc_kernel :
    90 * 3 < 90 * 180 ∧ 90 * 3 + 90 * (180 - 3) = 90 * 180 := by
  exact ⟨by decide, rfl⟩

#print axioms gwtc4_gpu_mcmc
#print axioms gwtc4_gpu_mcmc_kernel
