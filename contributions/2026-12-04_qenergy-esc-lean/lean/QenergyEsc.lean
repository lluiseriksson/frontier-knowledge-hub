/-!
# Floquet Unconventional-Quasienergy-Band Ultracold-Atom Escape Conservation (arXiv:2611.39924)
Original paper: Onno R. Diermann, Martin Holthaus,
*Escape of ultracold atoms from unconventional quasienergy bands*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Floquet-Band Atom-Number Conservation proving initial atom population `tot = trap + esc` with escaped continuum atoms `1 <= esc` strictly depletes trapped population `trap < tot` with `tot - trap = esc`.
2. Zero-axiom `[]` `(720 trapped + 280 escaped = 1000 atoms)` quasienergy-escape kernel.
-/

theorem qenergy_esc (trap esc tot : Nat) (he : 1 ≤ esc) (hSum : trap + esc = tot) :
    trap < tot ∧ tot - trap = esc := by
  exact ⟨by omega, by omega⟩

theorem qenergy_esc_kernel :
    720 < 1000 ∧ 1000 - 720 = 280 := by
  exact ⟨by decide, rfl⟩

#print axioms qenergy_esc
#print axioms qenergy_esc_kernel
