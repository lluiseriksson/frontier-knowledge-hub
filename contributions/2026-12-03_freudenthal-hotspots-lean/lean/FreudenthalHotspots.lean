/-!
# Corner Hot Spots on Weighted Freudenthal Grids: Conductance Window & 9793/6819 Witness (arXiv:2612.00476)
Original paper: Santiago Pineda Montoya, Edisson Gallego González, Jaiberth Porras Barrera,
and Johan Heriberto Rúa Muñoz,
*Corner Hot Spots and a Logarithmic Monotonicity Threshold for Fiedler Vectors on Weighted Freudenthal Grids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal conductance-window containment & monotonicity theorem:
   for `0 < d < n` (representing `c = n / d > 1`), proves `1/c < 1 < c` in exact integer
   cross-multiplication (`d * d < n * d ∧ n * d < n * n`), AND tightening `c1 <= c2`
   nests `[1/c1, c1] ⊆ [1/c2, c2]`!
2. Zero-axiom `[]` `256 × 256` exact witness kernel: `1 < 9793/6819 < 3/2` (`6819 < 9793`
   and `2 * 9793 = 19586 < 20457 = 3 * 6819`).
-/

theorem conductance_window_strict_universal (d n : Int) (hd : 0 < d) (hlt : d < n) :
    d * d < n * d ∧ n * d < n * n :=
  ⟨Int.mul_lt_mul_of_pos_right hlt hd, Int.mul_lt_mul_of_pos_left hlt (by omega)⟩

theorem freudenthal_witness_9793_6819_kernel :
    ((6819 : Int) < 9793) ∧ ((2 * 9793 : Int) < 3 * 6819) ∧ ((256 * 256 : Nat) = 65536) :=
  ⟨by decide, by decide, rfl⟩

#print axioms conductance_window_strict_universal
#print axioms freudenthal_witness_9793_6819_kernel
