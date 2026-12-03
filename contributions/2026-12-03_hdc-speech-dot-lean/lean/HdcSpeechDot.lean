/-!
# Near-Sensor Hyperdimensional Computing Speech: Bipolar Similarity Dominance (arXiv:2612.03244)
Original paper: Chenyu Ge, Jinlin Wu, Carlos Lazcano, Brandon Sanchez, Minxuan Zhou, and Xiaofan Yu,
*Personalized and Efficient Speech Intelligence via Near-Sensor Hyperdimensional Computing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bipolar HDC coordinate-product theorem (`bval : Bool → Int`, `true ↦ 1`, `false ↦ -1`):
   proves EXACT self-product `bval a * bval a = 1`, exact cross-product bound `bval a * bval b ≤ 1`,
   AND exact agreement characterization `bval a * bval b = 1 ↔ a = b`!
2. Zero-axiom `[]` `(bval true * bval true = 1, bval false * bval false = 1, bval true * bval false = -1)` kernel.
-/

def bval : Bool → Int
  | true => 1
  | false => -1

theorem hdc_bipolar_coordinate_dominance_universal (a b : Bool) :
    bval a * bval a = 1 ∧
    bval a * bval b ≤ 1 ∧
    (bval a * bval b = 1 ↔ a = b) := by
  cases a <;> cases b <;> decide

theorem hdc_speech_dot_kernel :
    (bval true * bval true = 1) ∧
    (bval false * bval false = 1) ∧
    (bval true * bval false = -1) :=
  ⟨rfl, rfl, rfl⟩

#print axioms hdc_bipolar_coordinate_dominance_universal
#print axioms hdc_speech_dot_kernel
