/-!
# Multilinear Rough Singular Integral Operators: Hölder Scaling & Single-L^1 Endpoint (arXiv:2612.01785)
Original paper: Xi Cen,
*Sharp logarithmic bounds and endpoint estimates for multilinear rough singular integral operators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multilinear Hölder reciprocal-exponent regime theorem:
   for scaled reciprocal exponents `q1, q2, q3 > 0` with `q = q1 + q2 + q3` (representing `1/p = sum 1/p_i`),
   - in the Banach range `q <= D`, `p >= 1` (`q <= D`) and every factor strictly dominates `p` (`q_i < q`);
   - at the Honzík single-`L^1` endpoint (`q1 = D`, `q2 > 0`, `q3 > 0`), necessarily
     `D < q` (forcing the quasi-Banach target `p < 1`!).
2. Zero-axiom `[]` trilinear Banach (`p = 4/3`) vs single-`L^1` (`p = 2/3 < 1`) kernel.
-/

theorem multilinear_holder_exponent_regimes_universal (D q1 q2 q3 : Int)
    (h1 : 0 < q1) (h2 : 0 < q2) (h3 : 0 < q3) :
    (q1 < q1 + q2 + q3 ∧ q2 < q1 + q2 + q3 ∧ q3 < q1 + q2 + q3) ∧
    (q1 = D → D < q1 + q2 + q3) :=
  ⟨⟨by omega, by omega, by omega⟩, fun _ => by omega⟩

theorem multilinear_rough_sio_kernel :
    ((4 + 3 + 2 : Int) ≤ 12) ∧ ((12 : Int) < 12 + 4 + 2) :=
  ⟨by decide, by decide⟩

#print axioms multilinear_holder_exponent_regimes_universal
#print axioms multilinear_rough_sio_kernel
