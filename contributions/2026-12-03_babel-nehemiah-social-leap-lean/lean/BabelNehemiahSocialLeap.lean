/-!
# From Babel to Nehemiah: Double-Well Welfare Tilting & Policy Complementarity (arXiv:2612.03455)
Original paper: Nazaria Solferino,
*From Babel to Nehemiah: Attention, Dignity, and the Possibility of a Social Leap*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal double-well welfare gap & education barrier flattening:
   `W(1) - W(-1) = 2 * (tau + s) > 0`, and reducing barrier parameter `a -> a - e` (`e > 0`)
   strictly lowers the Babel-to-saddle escape barrier `(a - e) - (tau + s) < a - (tau + s)`.
2. Universal supermodular policy complementarity: for `Phi(tau, s, e) = (tau + s) * e`,
   the discrete mixed second difference equals `dt * de > 0` whenever `dt > 0` and `de > 0`.
3. Zero-axiom `[]` Babel-to-Nehemiah policy tilt & supermodularity kernel.
-/

def dblWelfare (x a tau s : Int) : Int :=
  -(a * ((x * x - 1) * (x * x - 1))) + (tau + s) * x

theorem double_well_policy_tilt_and_barrier_universal (a e tau s : Int)
    (ht : 0 < tau) (hs : 0 < s) (he : 0 < e) :
    dblWelfare 1 a tau s - dblWelfare (-1) a tau s = 2 * (tau + s) ∧
    0 < dblWelfare 1 a tau s - dblWelfare (-1) a tau s ∧
    (dblWelfare (-1) (a - e) tau s - dblWelfare 0 (a - e) tau s) <
    (dblWelfare (-1) a tau s - dblWelfare 0 a tau s) := by
  unfold dblWelfare
  simp [Int.mul_zero, Int.mul_one, Int.mul_neg]
  exact ⟨by omega, by omega, by omega⟩

theorem policy_complementarity_supermodularity_universal (tau s e dt de : Int)
    (hdt : 0 < dt) (hde : 0 < de) :
    ((tau + dt + s) * (e + de) - (tau + dt + s) * e -
     (tau + s) * (e + de) + (tau + s) * e = dt * de) ∧
    0 < (tau + dt + s) * (e + de) - (tau + dt + s) * e -
        (tau + s) * (e + de) + (tau + s) * e := by
  have hid : (tau + dt + s) * (e + de) - (tau + dt + s) * e -
      (tau + s) * (e + de) + (tau + s) * e = dt * de := by
    rw [Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
    omega
  have hpos : 0 < dt * de := Int.mul_pos hdt hde
  rw [hid]
  exact ⟨rfl, hpos⟩

theorem babel_to_nehemiah_leap_kernel :
    (dblWelfare 1 8 2 1 - dblWelfare (-1) 8 2 1 = 6) ∧
    (dblWelfare (-1) 6 2 1 - dblWelfare 0 6 2 1 = 3) ∧
    (dblWelfare (-1) 8 2 1 - dblWelfare 0 8 2 1 = 5) :=
  ⟨rfl, rfl, rfl⟩

#print axioms double_well_policy_tilt_and_barrier_universal
#print axioms policy_complementarity_supermodularity_universal
#print axioms babel_to_nehemiah_leap_kernel
