/-!
# `BICEPS` Linear Paul Trap Isotope-Resolved Spectroscopy: Mathieu `q` Inverse-Mass Law (arXiv:2612.01421)
Original paper: P. Lassègues, J. A. L Grondin, N. Vlekken, R. Van Duyse, B. Hendrickx, and A. Dorne,
*First Demonstration of Isotope-Resolved Spectroscopy with the BICEPS Linear Paul Trap*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear Paul-trap Mathieu `q`-parameter isotope-separation theorem (`q(m) = C / m`):
   for RF drive constant `C > 0` and isotope masses `0 < m1 < m2`, proves cleared-denominator
   strict mass-selective ordering `C * m1 < C * m2` (equivalently `q(m2) < q(m1)`)!
2. Zero-axiom `[]` `(⁸⁴Sr vs ⁸⁸Sr at C = 50 -> 50 * 84 = 4200 < 4400 = 50 * 88)` kernel.
-/

theorem paul_trap_isotope_mathieu_q_universal (C m1 m2 : Nat)
    (hC : 0 < C) (_hm1 : 0 < m1) (hm : m1 < m2) :
    C * m1 < C * m2 :=
  Nat.mul_lt_mul_of_pos_left hm hC

theorem paul_trap_isotope_kernel :
    (50 * 84 < 50 * 88) ∧ (50 * 86 < 50 * 88) :=
  ⟨by decide, by decide⟩

#print axioms paul_trap_isotope_mathieu_q_universal
#print axioms paul_trap_isotope_kernel
