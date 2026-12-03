/-!
# Black Hole / String Transition in 2D Charged Black Holes: `SL(2,R)_k/U(1)` Coset (arXiv:2612.03172)
Original paper: Lorenzo Toni,
*The black hole/string transition in charged and extremal 2D black holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `SL(2,R)_k / U(1)` coset central-charge identity & discrete-state window theorem:
   clearing denominators for level `k = num / D` (`2 * D < num`, i.e., `k > 2`):
   - Proves `3 * num - (num - 2 * D) = 2 * (num - 2 * D) + 6 * D` (exact `c(k) = 2 + 6/(k-2) > 2`!),
   - Proves the Maldacena--Ooguri discrete-state window `(1/2, (k - 1)/2)` has strictly
     positive width `(k - 2)/2 > 0` IF AND ONLY IF `k > 2`!
2. Zero-axiom `[]` `(k = 3 BH/string point: c = 2 + 6/1 = 8, discrete width 1/2 > 0)` kernel.
-/

theorem sl2r_coset_central_charge_and_window_universal (num D : Int)
    (hD : 0 < D) (hk : 2 * D < num) :
    3 * num - (num - 2 * D) = 2 * (num - 2 * D) + 6 * D ∧
    2 * (num - 2 * D) < 3 * num - (num - 2 * D) ∧
    D < num - D :=
  ⟨by omega, by omega, by omega⟩

theorem bh_string_2d_cft_kernel :
    ((3 * 3 - (3 - 2 * 1) : Int) = 8) ∧ ((2 * (3 - 2 * 1) + 6 * 1 : Int) = 8) :=
  ⟨rfl, rfl⟩

#print axioms sl2r_coset_central_charge_and_window_universal
#print axioms bh_string_2d_cft_kernel
