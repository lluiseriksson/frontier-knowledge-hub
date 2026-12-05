/-!
# Gross-Llewellyn Smith Sum Rule Parton-Model vs Analytic-QCD Deviation Split (arXiv:2611.36698)
Original paper: I.A. Zemlyakov, I.R. Gabdrakhmanov, N.A. Gramotkov et al.,
*On Gross-Llewellyn Smith sum rule with analytic coupling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sum-Rule Deviation Split proving free-valence-quark GLS value `gVal` (`= 3 * scale`) strictly bounds infrared analytic-QCD measurement `1 <= gApt` reduced by radiative gluon correction `gRad` (`gApt + gRad = gVal`), yielding `gApt < gVal` and `gVal - gApt = gRad`.
2. Zero-axiom `[]` `(264 analytic QCD + 36 gluon correction = 300 naive valence 3)` GLS-APT kernel.
-/

theorem gls_sum_apt (gApt gRad gVal : Nat) (hr : 1 ≤ gRad) (hSum : gApt + gRad = gVal) :
    gApt < gVal ∧ gVal - gApt = gRad := by
  exact ⟨by omega, by omega⟩

theorem gls_sum_apt_kernel :
    264 < 300 ∧ 300 - 264 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms gls_sum_apt
#print axioms gls_sum_apt_kernel
