/-!
# Asynchronous Cell-Free Massive MIMO: Cyclic-Prefix Arrival-Skew Absorption (arXiv:2612.02994)
Original paper: Gangle Sun, Xiayang Chen, Yuqi Chen, Xinrui Li, Ruoguang Li, and Wenjin Wang,
*Diffusion-Enhanced Joint Channel Estimation and Data Detection for Asynchronous Cell-Free Massive MIMO Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asynchronous-AP cyclic-prefix absorption theorem (`tmin ≤ t ≤ tmax`, `tmax - tmin ≤ Tcp`):
   proves EVERY intermediate distributed access point's relative delay fits inside the cyclic prefix
   `t - tmin ≤ Tcp` AND exact headroom `tmax - t ≤ Tcp - (t - tmin)`!
2. Zero-axiom `[]` `(tmin = 10, t = 30, tmax = 42, Tcp = 40 -> 30 - 10 = 20 ≤ 40)` kernel.
-/

theorem cfmimo_async_cp_absorption_universal (tmin t tmax Tcp : Nat)
    (h1 : tmin ≤ t) (h2 : t ≤ tmax) (hcp : tmax - tmin ≤ Tcp) :
    t - tmin ≤ Tcp ∧ tmax - t ≤ Tcp - (t - tmin) :=
  ⟨by omega, by omega⟩

theorem cfmimo_async_cp_kernel :
    (30 - 10 ≤ 40) ∧ (42 - 30 ≤ 40 - (30 - 10)) :=
  ⟨by decide, by decide⟩

#print axioms cfmimo_async_cp_absorption_universal
#print axioms cfmimo_async_cp_kernel
