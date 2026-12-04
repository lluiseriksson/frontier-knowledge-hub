/-!
# REPR End-to-End Latent Diffusion Joint-Objective Contraction Bound (arXiv:2612.05496)
Original paper: Haowen Cui, Ge Wu, Shuo Chen, Jiajun Zhu, Chuanye Wang, Bo Dai, Xiang Li, Jun Li, Jian Yang,
*REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint-Tuning Loss Contraction proving reducing denoising loss `lDiff' <= lDiff` and representation-reconstruction loss `lRec' <= lRec` under weight `lam` monotonically reduces joint objective `lDiff' + lam * lRec' <= lDiff + lam * lRec`:
2. Zero-axiom `[]` `(lDiff = 20 -> 15, lRec = 8 -> 5, lam = 2)` REPR joint-tuning kernel.
-/

theorem repr_ldm_tune (lDiff lDiff' lRec lRec' lam : Nat)
    (hD : lDiff' ≤ lDiff) (hR : lRec' ≤ lRec) :
    lDiff' + lam * lRec' ≤ lDiff + lam * lRec := by
  have hM : lam * lRec' ≤ lam * lRec := Nat.mul_le_mul_left lam hR
  omega

theorem repr_ldm_kernel : 15 + 2 * 5 ≤ 20 + 2 * 8 := by
  decide

#print axioms repr_ldm_tune
#print axioms repr_ldm_kernel
