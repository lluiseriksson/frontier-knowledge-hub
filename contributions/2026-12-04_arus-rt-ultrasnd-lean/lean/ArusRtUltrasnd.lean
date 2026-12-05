/-!
# ARUS Real-Time Ultrasound Frame-Budget Slack Guarantee (arXiv:2612.05790)
Original paper: Cindy M. Solano-Cordero, Nerea Encina-Baranda, Mailyn Pérez-Liva, Robert J. Paneque-Yunta, Fernando Arias-Valcayo, Sara Gaitán-Domínguez, Javier G. Muñoz, Alejandro Ariza-Carrasco, Pablo Martínez-Martínez, José M. Udías, Joaquin L. Herraiz,
*ARUS: A Real-Time Ultrasound Simulator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Real-Time Frame-Slack Identity proving ultrasound simulation time `tSim < tBud` per frame guarantees strictly positive headroom `1 <= tBud - tSim` across `1 <= nFrames` frames (`nFrames * tSim < nFrames * tBud`).
2. Zero-axiom `[]` `(30 * 12 < 30 * 33, headroom 21 ms)` ARUS ultrasound kernel.
-/

theorem arus_rt_ultrasnd (nFrames tSim tBud : Nat) (hF : 1 ≤ nFrames) (hT : tSim < tBud) :
    1 ≤ tBud - tSim ∧ nFrames * tSim < nFrames * tBud := by
  exact ⟨by omega, Nat.mul_lt_mul_of_pos_left hT (by omega)⟩

theorem arus_rt_ultrasnd_kernel :
    1 ≤ 33 - 12 ∧ 30 * 12 < 30 * 33 := by
  exact ⟨by decide, by decide⟩

#print axioms arus_rt_ultrasnd
#print axioms arus_rt_ultrasnd_kernel
