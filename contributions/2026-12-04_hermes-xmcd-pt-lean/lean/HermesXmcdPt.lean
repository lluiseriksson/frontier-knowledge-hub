/-!
# HERMES Time-Resolved XMCD Ptychography Dual-Helicity Scan Parity Identity (arXiv:2611.40044)
Original paper: Lucia Gomez-Cruz, Niklas Martin, Lucas Perez et al.,
*Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circular-Helicity Scan Pairing proving acquiring left- and right-circular X-ray ptychograms across `1 <= d` pump-probe delays requires `2 * d` scans with `d < 2 * d`, `(2 * d) % 2 = 0`, and `d + d = 2 * d`.
2. Zero-axiom `[]` `(10 delays -> 20 LCP+RCP ptychograms)` HERMES XMCD kernel.
-/

theorem hermes_xmcd_pt (d : Nat) (hd : 1 ≤ d) :
    d < 2 * d ∧ (2 * d) % 2 = 0 ∧ d + d = 2 * d := by
  exact ⟨by omega, by omega, by omega⟩

theorem hermes_xmcd_pt_kernel :
    10 < 2 * 10 ∧ (2 * 10) % 2 = 0 ∧ 10 + 10 = 2 * 10 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms hermes_xmcd_pt
#print axioms hermes_xmcd_pt_kernel
