/-!
# SpikeRSI Spiking Neural Network Event-Driven Synaptic Energy Bound (arXiv:2612.05516)
Original paper: Wangcheng Tao, Zhanglu Yan, Kaiwen Tang, Weng-Fai Wong,
*SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Event-Driven SNN Energy Dominance proving that with `nSilent >= 1` non-spiking neurons (`nFire + nSilent = nTot`) and accumulate energy `eAc <= eMac` (`1 <= eMac`), SNN dynamic energy strictly beats dense MAC energy `nFire * eAc < nTot * eMac`:
2. Zero-axiom `[]` `(nFire = 15, nSilent = 85, nTot = 100, eAc = 1, eMac = 5)` SpikeRSI kernel.
-/

theorem spikersi_snn (nFire nSilent nTot eAc eMac : Nat)
    (hPart : nFire + nSilent = nTot) (hSil : 1 ≤ nSilent)
    (hEn : eAc ≤ eMac) (hMac : 1 ≤ eMac) :
    nFire * eAc < nTot * eMac := by
  have h1 : nFire * eAc ≤ nFire * eMac := Nat.mul_le_mul_left nFire hEn
  have h2 : nFire * eMac < nTot * eMac := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  exact Nat.lt_of_le_of_lt h1 h2

theorem spikersi_kernel : 15 * 1 < 100 * 5 := by
  decide

#print axioms spikersi_snn
#print axioms spikersi_kernel
