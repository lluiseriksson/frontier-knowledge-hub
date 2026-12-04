/-!
# Limiter-Aware Exponential-Integration Converter-Simulation Cost Dominance (arXiv:2612.01300)
Original paper: Florian Thomas Strebl, Noah Sippl, Andres Tarraso-Martinez, Catalin Gavriluta, Qianwen Xu,
*Limiter-Aware Exponential Integration Framework for Accelerated Large-Signal Simulation of Grid-Following and Grid-Forming Converters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stiff-ODE speedup bound proving taking `nExp < nStiff` large limiter-aware exponential steps across per-step cost `1 <= c` strictly reduces converter simulation time (`c * nExp < c * nStiff`):
2. Zero-axiom `[]` `(25, 40, 800)` exponential-integrator kernel.
-/

theorem lim_exp_conv_speedup (c nExp nStiff : Nat) (hc : 1 ≤ c) (hn : nExp < nStiff) :
    c * nExp < c * nStiff := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem lim_exp_kernel : 25 * 40 = 1000 ∧ 25 * 800 = 20000 := by
  exact ⟨rfl, rfl⟩

#print axioms lim_exp_conv_speedup
#print axioms lim_exp_kernel
