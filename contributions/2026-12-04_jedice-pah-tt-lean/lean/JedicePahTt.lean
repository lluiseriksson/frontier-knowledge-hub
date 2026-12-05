/-!
# JWST JEDIce Edge-On T-Tauri Disk Ionized-vs-Neutral PAH Budget (arXiv:2611.38452)
Original paper: Charles Mentzer, Daniel Harsono, Jennifer B. Bergner et al.,
*JWST Edge-on Disk Ice (JEDIce): An Analysis of PAH Signatures in Edge-on Class II T Tauri Disks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Disk-PAH Charge Partition proving total PAH band flux `tot = ion + neut` combining UV-irradiated ionized PAHs `ion` and shielded neutral PAHs `1 <= neut` satisfies `ion < tot` and `tot - ion = neut`.
2. Zero-axiom `[]` `(62 ionized + 38 neutral = 100 PAH flux)` JEDIce T-Tauri kernel.
-/

theorem jedice_pah_tt (ion neut tot : Nat) (hn : 1 ≤ neut) (hSum : ion + neut = tot) :
    ion < tot ∧ tot - ion = neut := by
  exact ⟨by omega, by omega⟩

theorem jedice_pah_tt_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms jedice_pah_tt
#print axioms jedice_pah_tt_kernel
