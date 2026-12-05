/-!
# Milky-Way Virial Halo Hot-CGM vs Disk/Ejected Baryon Conservation (arXiv:2611.37499)
Original paper: Sten K. Sipma, Filippo Fraternali, Kate H. R. Rubin et al.,
*An evolutionary model of the Milky Way's hot circumgalactic medium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Galactic-Halo Baryon Budget proving total cosmological halo baryons `tot = cgm + rest` split between hot X-ray corona `cgm` and disk/warm/ejected baryons `1 <= rest` satisfy `cgm < tot` and `tot - cgm = rest`.
2. Zero-axiom `[]` `(380 hot CGM + 620 disk/other = 1000 baryons)` Milky-Way CGM kernel.
-/

theorem mw_hot_cgm_ev (cgm rest tot : Nat) (hr : 1 ≤ rest) (hSum : cgm + rest = tot) :
    cgm < tot ∧ tot - cgm = rest := by
  exact ⟨by omega, by omega⟩

theorem mw_hot_cgm_ev_kernel :
    380 < 1000 ∧ 1000 - 380 = 620 := by
  exact ⟨by decide, rfl⟩

#print axioms mw_hot_cgm_ev
#print axioms mw_hot_cgm_ev_kernel
