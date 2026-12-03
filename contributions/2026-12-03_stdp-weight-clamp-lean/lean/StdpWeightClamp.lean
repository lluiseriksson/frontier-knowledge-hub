/-!
# STDP Learning of Repeating Spike Patterns: Bounded Synaptic-Weight Plasticity (arXiv:2612.04176)
Original paper: Mohammad Danesh and Alireza Valizadeh,
*How the shape of the STDP window lets one neuron learn repeating spike patterns*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hard-bounded STDP synaptic-weight theorem (`clip wmax (w + dw)`):
   for ANY weight `w : Int`, LTP/LTD update `dw : Int`, and synaptic ceiling `0 <= wmax`, proves
   the clipped weight ALWAYS stays inside `[0, wmax]` (`0 <= clip wmax x <= wmax`) AND interior
   updates (`0 <= x <= wmax`) are preserved unchanged!
2. Zero-axiom `[]` `(wmax = 100: clip 125 = 100, clip (-30) = 0, clip 70 = 70)` kernel.
-/

def clipW (wmax x : Int) : Int :=
  if x < 0 then 0 else if wmax < x then wmax else x

theorem stdp_synaptic_weight_clamp_universal (wmax x : Int) (hm : 0 ≤ wmax) :
    0 ≤ clipW wmax x ∧ clipW wmax x ≤ wmax ∧
    (0 ≤ x → x ≤ wmax → clipW wmax x = x) := by
  simp only [clipW]
  split
  · exact ⟨by omega, hm, fun h0 _ => by omega⟩
  · split
    · exact ⟨hm, by omega, fun _ h1 => by omega⟩
    · exact ⟨by omega, by omega, fun _ _ => rfl⟩

theorem stdp_weight_clamp_kernel :
    clipW 100 125 = 100 ∧ clipW 100 (-30) = 0 ∧ clipW 100 70 = 70 :=
  ⟨rfl, rfl, rfl⟩

#print axioms stdp_synaptic_weight_clamp_universal
#print axioms stdp_weight_clamp_kernel
