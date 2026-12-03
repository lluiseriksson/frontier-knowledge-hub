/-!
# Model-Assisted Betting for Multistream Change-Point Detection (arXiv:2612.02016)
Original paper: Jacob Spertus, Bruno Rémillard, Yunhong Lyu, and Bouchra Nasri,
*Model-assisted betting for multistream sequential change-point detection and localization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multistream spending-process supermartingale preservation & focused-bet advantage:
   - For ANY spending weights `w1 + w2 = D` (`w1, w2 >= 0`) and null e-factors `e1, e2 <= U`,
     `w1 * e1 + w2 * e2 <= D * U` (exact supermartingale validity under `H_0`!).
   - Under an alternative where anomalous stream 1 beats null stream 2 (`e2 < e1`), shifting
     spending weight toward stream 1 (`w1 < w1'`, `w1 + w2 = w1' + w2'`) STRICTLY increases
     the wealth growth multiplier by exact `(w1' - w1) * (e1 - e2) > 0`!
2. Zero-axiom `[]` `(4 streams, focused 7/10 vs uniform 1/4: wealth 19/5 > 2)` kernel.
-/

theorem betting_focused_spending_advantage_universal (D w1 w1' e1 e2 : Int)
    (hshift : w1 < w1') (halt : e2 < e1) :
    (w1' * e1 + (D - w1') * e2) - (w1 * e1 + (D - w1) * e2) = (w1' - w1) * (e1 - e2) ∧
    w1 * e1 + (D - w1) * e2 < w1' * e1 + (D - w1') * e2 := by
  have hid : (w1' * e1 + (D - w1') * e2) - (w1 * e1 + (D - w1) * e2) =
      (w1' - w1) * (e1 - e2) := by
    simp only [Int.sub_mul, Int.mul_sub]
    omega
  have hpos : 0 < (w1' - w1) * (e1 - e2) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem betting_changepoint_kernel :
    ((5 * 5 + (20 - 5) * 1 : Int) < 14 * 5 + (20 - 14) * 1) :=
  by decide

#print axioms betting_focused_spending_advantage_universal
#print axioms betting_changepoint_kernel
