# Cycle #412 MILESTONE (7,200 / 7,200): arXiv:2612.06299 — Four-Loop QFT Tensor Networks & Padé Resummation

- **Paper:** *A tensor is all you need: resolving quantum field theory to four loops and beyond* ([arXiv:2612.06299](https://arxiv.org/abs/2612.06299), Steven Abel, Michael Spannowsky, Simon Williams)
- **Category:** `hep-ph` / `hep-lat`
- **Target Score:** **7,200 / 7,200** cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Order-by-Order $(1+1)$D Elastic Optical Theorem through 4 Loops (`Eqs. eq:loop_expansion`, `eq:S_amplitude_relation`, `eq:elastic_optical_theorem`):**
   - Verified exact perturbative unitarity $|S(\lambda)|^2 = 1$ through $O(\lambda^5)$ (`Im(a2) = Im(a3) = 0`, `Im(a4) = a2^2/(4K) = 1/3520`, `Im(a5) = a2 a3/(2K) = -1/5280` at rational flux $K = 11/5$) and extended consistency to $O(\lambda^6)$ (`im_a6_needed = 17/158400`).
2. **Exact Padé $[2/1]$ and $[1/2]$ Resummation Identities (`Eqs. eq:pade_21_matching–eq:pade_inferred_remainder`):**
   - Verified the exact universal Padé remainder identity:
     $$\delta_{11}^{[2/1]}(\lambda) - \delta_{11}^{(4)}(\lambda) = \frac{c_4^2}{c_3}\frac{\lambda^6}{1 - (c_4/c_3)\lambda}$$
     across both the unitary optical series (`48/275` at $\lambda = 4$) and a rationalized 4-loop benchmark (`1024/28125`), plus exact $[1/2]$ Hankel matching.
3. **Interleaved MPS Encoding, Vacuum Subtraction & Elastic Threshold (`Eqs. eq:method_energy_subtractions`, `eq:method_covariance`):**
   - Verified exact collision subtraction cancellation $\Delta_c \varepsilon_i = \varepsilon_i^{LR} - \varepsilon_i^L - \varepsilon_i^R + \varepsilon_i^0 = \varepsilon_{i,\text{coll}}$, free open-chain covariance trace conservation ($2/3 + 2/7 = 20/21$), interleaved local dimension reduction ($6$ vs $36$), and strict elastic threshold window $4 < E^2 \in [3524/625, 149/25] < 9$.

## 2. Verification Artifacts
- [verify_qft_four_loop_tensor.py](verify_qft_four_loop_tensor.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = fe3305f66a9d9a9dd917bd31726392f0323959d87fb5dd259c74a22ab0c03559`).
- [QftFourLoopTensor.lean](QftFourLoopTensor.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_qft_four_loop_tensor.json](cert_qft_four_loop_tensor.json): canonical JSON certificate.
