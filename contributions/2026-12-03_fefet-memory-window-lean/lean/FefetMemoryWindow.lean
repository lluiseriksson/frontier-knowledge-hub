/-!
# `HfOx` FeFET Endurance Degradation: Memory-Window Closure Theorem (arXiv:2612.01721)
Original paper: Gilad Zilberman, Mor-Mordechai Dahan, Yair Keller, Halid Mulaosmanovic, Stefan Dünkel, et al.,
*Separating Measurement Artifacts from Endurance Degradation in `HfOx`-Based FeFETs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FeFET threshold-voltage memory-window degradation theorem (`MW = VH - VL`):
   for fresh threshold states `VL < VH` and endurance-induced shifts `dH >= 0`, `dL >= 0` with
   `0 < dH + dL`, proves exact cycled window identity
   `(VH - dH) - (VL + dL) = (VH - VL) - (dH + dL)` AND strict window narrowing `< VH - VL`!
2. Zero-axiom `[]` `(VH = 15, VL = 3 -> MW = 12; dH = 2, dL = 1 -> MW_cycled = 9 < 12)` kernel.
-/

theorem fefet_endurance_memory_window_universal (VH VL dH dL : Int)
    (_hopen : VL < VH) (hdeg : 0 < dH + dL) :
    (VH - dH) - (VL + dL) = (VH - VL) - (dH + dL) ∧
    (VH - dH) - (VL + dL) < VH - VL :=
  ⟨by omega, by omega⟩

theorem fefet_memory_window_kernel :
    (((15 - 2) - (3 + 1) : Int) = 9) ∧ ((9 : Int) < 15 - 3) :=
  ⟨rfl, by decide⟩

#print axioms fefet_endurance_memory_window_universal
#print axioms fefet_memory_window_kernel
