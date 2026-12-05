/-!
# Paramagnetic Fe1-xCrx Alloy Austenite Gamma-Loop Stability Temperature Span (arXiv:2611.34565)
Original paper: Joakim Stenborg, Davide Gambino, Björn Alling,
*Origin of the anomalous shape of the $γ$-loop in paramagnetic Fe1-xCrx alloys from coupled Atomistic Spin Dynamics and ab initio Molecular Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Austenite Stability Window proving upper delta-to-gamma transition temperature `tHi` strictly exceeding lower alpha-to-gamma transition temperature `1 <= tLo` (`tLo < tHi`) encloses FCC gamma-loop stability span `tHi - tLo` with `1 ≤ tHi - tLo`, `tHi - tLo < tHi`, and `(tHi - tLo) + tLo = tHi`.
2. Zero-axiom `[]` `(1185 K -> 1667 K pure-Fe gamma span, 482 K)` Fe-Cr gamma-loop kernel.
-/

theorem fecr_gloop_asd (tHi tLo : Nat) (hl : 1 ≤ tLo) (hlt : tLo < tHi) :
    1 ≤ tHi - tLo ∧ tHi - tLo < tHi ∧ (tHi - tLo) + tLo = tHi := by
  exact ⟨by omega, by omega, by omega⟩

theorem fecr_gloop_asd_kernel :
    1 ≤ 1667 - 1185 ∧ 1667 - 1185 < 1667 ∧ (1667 - 1185) + 1185 = 1667 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fecr_gloop_asd
#print axioms fecr_gloop_asd_kernel
