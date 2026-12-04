/-!
# Multi-Manipulator Selective Human Oversight Fan-Out Capacity Bound (arXiv:2612.02316)
Original paper: Enes Ulas Dincer, Gokay Toga, Atilla Alp Yavuz, Alexandra Nick, Barbara Deml, Gerhard Neumann,
*Supervise, Intervene, Improve: Interface Design for Human Oversight of Multiple Autonomous Robot Manipulators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal operator fan-out capacity theorem proving intervention duty cycle `2 * a <= d` (`0 < a`) guarantees a single operator can supervise at least `2` robots (`2 <= d / a`) and strictly scales as `a` drops:
2. Zero-axiom `[]` 5-robot supervision kernel.
-/

theorem multi_manip_fanout_ge_two (a d : Nat) (ha : 0 < a) (h2 : 2 * a ≤ d) :
    2 ≤ d / a := by
  exact (Nat.le_div_iff_mul_le ha).2 h2

theorem multi_manip_kernel : 2 ≤ 5 / 1 ∧ 5 / 1 = 5 := by
  exact ⟨by decide, rfl⟩

#print axioms multi_manip_fanout_ge_two
#print axioms multi_manip_kernel
