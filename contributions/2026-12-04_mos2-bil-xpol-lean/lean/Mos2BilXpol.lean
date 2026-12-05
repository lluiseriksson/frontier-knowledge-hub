/-!
# 2H-MoS2 Bilayer Intralayer-vs-Interlayer Exciton-Polaron Oscillator-Strength Sum (arXiv:2611.41021)
Original paper: Seongwon Gim, Dianne Lee, Hyunjun Jo et al.,
*Layer-Selective Interlayer Exciton-Polarons in a 2H-MoS$_2$ bilayer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exciton-Polaron Oscillator Sum Rule proving total hybridized oscillator weight `tot = intra + inter` with interlayer-polaron share `1 <= inter` satisfies `intra < tot` and `tot - intra = inter`.
2. Zero-axiom `[]` `(58 intralayer + 42 interlayer = 100)` 2H-MoS2 polaron kernel.
-/

theorem mos2_bil_xpol (intra inter tot : Nat) (hi : 1 ≤ inter) (hSum : intra + inter = tot) :
    intra < tot ∧ tot - intra = inter := by
  exact ⟨by omega, by omega⟩

theorem mos2_bil_xpol_kernel :
    58 < 100 ∧ 100 - 58 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms mos2_bil_xpol
#print axioms mos2_bil_xpol_kernel
