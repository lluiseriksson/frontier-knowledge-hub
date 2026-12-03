/-!
# TOD-MACE Component-Resolved Non-Covalent Energy Triangle Error Bound (arXiv:2612.03400)
Original paper: Qiang Zhang, Weihao Jiang, Jian Jiang, Wei Wu, and Peifeng Su,
*TOD-MACE: A Physics-Aware Component-Resolved Equivariant Neural Network for Non-Covalent Interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-component non-covalent interaction triangle-error theorem:
   for component prediction errors `(d1, d2, d3, d4)` (electrostatics, exchange, induction, dispersion)
   bounded by `|d_i| <= b_i` (`-b_i <= d_i <= b_i`), proves the total interaction energy error
   `d1 + d2 + d3 + d4` obeys `-(b1 + b2 + b3 + b4) <= d1 + d2 + d3 + d4 <= b1 + b2 + b3 + b4`!
2. Zero-axiom `[]` `(water-dimer benchmark: exact E_tot = -50/10, |err_tot| = 2/10 <= 4/10)` kernel.
-/

theorem noncovalent_4comp_error_triangle_universal (d1 d2 d3 d4 b1 b2 b3 b4 : Int)
    (h1l : -b1 ≤ d1) (h1u : d1 ≤ b1)
    (h2l : -b2 ≤ d2) (h2u : d2 ≤ b2)
    (h3l : -b3 ≤ d3) (h3u : d3 ≤ b3)
    (h4l : -b4 ≤ d4) (h4u : d4 ≤ b4) :
    -(b1 + b2 + b3 + b4) ≤ d1 + d2 + d3 + d4 ∧
    d1 + d2 + d3 + d4 ≤ b1 + b2 + b3 + b4 :=
  ⟨by omega, by omega⟩

theorem todmace_noncov_kernel :
    ((-82 + 64 + (-15) + (-17) : Int) = -50) ∧
    (((-81 + 65 + (-16) + (-16)) - (-50) : Int) = 2) ∧ ((2 : Int) ≤ 4) :=
  ⟨rfl, rfl, by decide⟩

#print axioms noncovalent_4comp_error_triangle_universal
#print axioms todmace_noncov_kernel
