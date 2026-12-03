/-!
# Tiny Spiking Network for Adaptive `sEMG` Gesture Decoding: LIF Threshold Separation (arXiv:2612.03573)
Original paper: Alessio Caviglia, Filippo Marostica, Alessandro Savino, and Stefano Di Carlo,
*Tiny Spiking Network for Adaptive `sEMG` Gesture Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LIF spiking-neuron threshold-trigger theorem (`Vrst < Vth`, `V < Vth`):
   proves that synaptic input current `I` triggers an action potential (`Vth <= V + I`) IF AND ONLY IF
   `Vth - V <= I`, AND any stronger stimulus `I < I2` also fires!
2. Zero-axiom `[]` `(Vrst = 0 < V = 70 < Vth = 100: I = 20 silent, I = 30 fires)` kernel.
-/

theorem lif_neuron_threshold_trigger_universal (Vrst V Vth I I2 : Int)
    (_hrst : Vrst < Vth) (_hsub : V < Vth) :
    (Vth ≤ V + I ↔ Vth - V ≤ I) ∧
    (Vth ≤ V + I → I < I2 → Vth < V + I2) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun h1 h2 => by omega⟩

theorem semg_lif_spike_kernel :
    ((70 + 20 : Int) < 100) ∧ ((100 : Int) ≤ 70 + 30) :=
  ⟨by decide, by decide⟩

#print axioms lif_neuron_threshold_trigger_universal
#print axioms semg_lif_spike_kernel
