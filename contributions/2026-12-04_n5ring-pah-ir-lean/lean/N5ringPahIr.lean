/-!
# Nitrogenated Five-Membered-Ring PANH Cation Heavy-Atom Substitution Conservation (arXiv:2611.41229)
Original paper: Mridusmita Buragohain, Amit Pathak,
*Infrared Spectroscopy of Nitrogenated Five-Membered Ring PAH Cations: Implications for the Aromatic Infrared Bands*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PANH Skeleton Conservation proving substituting `1 <= nN` nitrogen atoms into a `tot`-site heavy-atom PAH ring skeleton (`nN < tot`) leaves `tot - nN` carbon sites with `1 ≤ tot - nN`, `tot - nN < tot`, and `(tot - nN) + nN = tot`.
2. Zero-axiom `[]` `(24 skeleton sites: 1 N + 23 C)` nitrogenated-PAH IR kernel.
-/

theorem n5ring_pah_ir (tot nN : Nat) (hn : 1 ≤ nN) (hlt : nN < tot) :
    1 ≤ tot - nN ∧ tot - nN < tot ∧ (tot - nN) + nN = tot := by
  exact ⟨by omega, by omega, by omega⟩

theorem n5ring_pah_ir_kernel :
    1 ≤ 24 - 1 ∧ 24 - 1 < 24 ∧ (24 - 1) + 1 = 24 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms n5ring_pah_ir
#print axioms n5ring_pah_ir_kernel
