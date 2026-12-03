/-!
# EUV Pulse Characterization via Volkov Sidebands: Exact Energy-Ladder Symmetry (arXiv:2612.04115)
Original paper: Takuya Okamoto, Ryo Yoshioka, Kohei Nagai, Yasushi Shinohara, Yoji Kunihashi, et al.,
*In situ extreme-ultraviolet pulse characterization via momentum-resolved Volkov sidebands*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Volkov sideband ladder spacing & mirror-symmetry theorem (`E(n) = E0 + n * hw`):
   proves for EVERY central kinetic energy `E0`, IR dressing photon energy `hw > 0`, and sideband
   order `n : Int` that `E(n + 1) - E(n) = hw > 0` AND `(E(n) + E(-n)) = 2 * E0`!
2. Zero-axiom `[]` `(E0 = 40, hw = 3, n = 2 -> E(+2) = 46, E(-2) = 34, sum = 80 = 2*40)` kernel.
-/

def volkovE (E0 hw n : Int) : Int := E0 + n * hw

theorem volkov_sideband_ladder_symmetry_universal (E0 hw n : Int) (hhw : 0 < hw) :
    volkovE E0 hw (n + 1) - volkovE E0 hw n = hw ∧
    volkovE E0 hw n + volkovE E0 hw (-n) = 2 * E0 ∧
    volkovE E0 hw n < volkovE E0 hw (n + 1) := by
  simp only [volkovE, Int.add_mul, Int.one_mul, Int.neg_mul]
  exact ⟨by omega, by omega, by omega⟩

theorem euv_volkov_sideband_kernel :
    volkovE 40 3 2 = 46 ∧ volkovE 40 3 (-2) = 34 ∧ volkovE 40 3 2 + volkovE 40 3 (-2) = 80 :=
  ⟨rfl, rfl, rfl⟩

#print axioms volkov_sideband_ladder_symmetry_universal
#print axioms euv_volkov_sideband_kernel
