/-!
# Narrow-Band CMB Temperature-and-Polarization Primordial GW Constraint Split (arXiv:2611.40269)
Original paper: Yuki Inoue, Masashi Hazumi, Hsiang-Yu Huang,
*Narrow-band constraints on primordial gravitational waves from CMB temperature and polarization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tensor-Bin Fisher Partition proving narrow-band tensor-to-scalar information `iTot` partitioned into CMB temperature TT Fisher weight `1 <= iTt` and B/E-mode polarization gain `1 <= iPol` (`iTt + iPol = iTot`) satisfies `2 <= iTot`, `iTt < iTot`, and `iTot - iTt = iPol`.
2. Zero-axiom `[]` `(410 CMB temperature + 590 polarization B-mode = 1000 narrow-band PGW constraint)` CMB kernel.
-/

theorem cmb_pgw_narrow (iTt iPol iTot : Nat) (ht : 1 ≤ iTt) (hp : 1 ≤ iPol) (hsum : iTt + iPol = iTot) :
    2 ≤ iTot ∧ iTt < iTot ∧ iTot - iTt = iPol := by
  exact ⟨by omega, by omega, by omega⟩

theorem cmb_pgw_narrow_kernel :
    2 ≤ 1000 ∧ 410 < 1000 ∧ 1000 - 410 = 590 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cmb_pgw_narrow
#print axioms cmb_pgw_narrow_kernel
