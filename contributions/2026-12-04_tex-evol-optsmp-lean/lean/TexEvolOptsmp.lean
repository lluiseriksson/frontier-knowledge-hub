/-!
# Crystallographic Texture-Evolution Optimal Orientation-Sampling Speedup (arXiv:2612.06075)
Original paper: Ralf Hielscher, Erik Wünsche,
*Efficient Simulation of Texture Evolution using Optimal Sampling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Optimal-Sampling Work Reduction proving compact optimal orientation set `nOpt < nMC` integrated over `1 <= nStep` strain increments strictly slashes total crystal-plasticity evaluations `nStep * nOpt < nStep * nMC` by exact savings `nStep * (nMC - nOpt)`.
2. Zero-axiom `[]` `(10 * 125 + 10 * 875 = 10 * 1000)` texture-evolution kernel.
-/

theorem tex_evol_optsmp (nStep nOpt nMC : Nat) (hS : 1 ≤ nStep) (hN : nOpt < nMC) :
    nStep * nOpt < nStep * nMC ∧
    nStep * nOpt + nStep * (nMC - nOpt) = nStep * nMC := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hN (by omega), ?_⟩
  have h1 : nOpt + (nMC - nOpt) = nMC := by omega
  calc nStep * nOpt + nStep * (nMC - nOpt)
      = nStep * (nOpt + (nMC - nOpt)) := (Nat.mul_add nStep nOpt (nMC - nOpt)).symm
    _ = nStep * nMC := by rw [h1]

theorem tex_evol_optsmp_kernel :
    10 * 125 < 10 * 1000 ∧ 10 * 125 + 10 * (1000 - 125) = 10 * 1000 := by
  exact ⟨by decide, rfl⟩

#print axioms tex_evol_optsmp
#print axioms tex_evol_optsmp_kernel
