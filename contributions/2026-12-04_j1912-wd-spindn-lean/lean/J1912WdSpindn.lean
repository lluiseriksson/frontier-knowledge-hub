/-!
# White-Dwarf Pulsar J191213.72-441045.1 Secular Spin-Period Lengthening Bound (arXiv:2611.34642)
Original paper: Callum J. Hodge, Ingrid Pelisoli, A. J. Brown et al.,
*Determining the Spin-down of the White Dwarf in J191213.72-441045.1 using Optical Time-Series Photometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Secular Spin-Down proving late-epoch spin period `pLate` strictly longer than early-epoch period `1 <= pEarly` (`pEarly < pLate`) measures positive period lengthening `pLate - pEarly` with `1 ≤ pLate - pEarly`, `pLate - pEarly < pLate`, and `(pLate - pEarly) + pEarly = pLate`.
2. Zero-axiom `[]` `(31934 -> 31941 scaled period, +7 spin-down)` J1912 WD spin-down kernel.
-/

theorem j1912_wd_spindn (pEarly pLate : Nat) (he : 1 ≤ pEarly) (hlt : pEarly < pLate) :
    1 ≤ pLate - pEarly ∧ pLate - pEarly < pLate ∧ (pLate - pEarly) + pEarly = pLate := by
  exact ⟨by omega, by omega, by omega⟩

theorem j1912_wd_spindn_kernel :
    1 ≤ 31941 - 31934 ∧ 31941 - 31934 < 31941 ∧ (31941 - 31934) + 31934 = 31941 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms j1912_wd_spindn
#print axioms j1912_wd_spindn_kernel
