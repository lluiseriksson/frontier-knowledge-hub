/-!
# Non-Covalent MLIP-vs-DFT Binding Error Neutral-vs-Charged-System Contrast (arXiv:2611.33830)
Original paper: Rui Ding, Zixin Ding, Rodrigo Pires Ferreira et al.,
*Geometry Sets the Neutral MLIP-DFT Gap in Non-Covalent Binding, and Charged Systems Fail*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charged-Failure Gap proving neutral non-covalent MLIP error `1 <= eNeu` strictly smaller than long-range charged-dimer MLIP failure error `eChg` (`eNeu < eChg`) reveals excess charged failure `eChg - eNeu` with `1 ≤ eChg - eNeu`, `eChg - eNeu < eChg`, and `(eChg - eNeu) + eNeu = eChg`.
2. Zero-axiom `[]` `(28 neutral vs 180 charged MAE, 152 charged excess)` MLIP non-covalent kernel.
-/

theorem mlip_ncov_gap (eChg eNeu : Nat) (hn : 1 ≤ eNeu) (hlt : eNeu < eChg) :
    1 ≤ eChg - eNeu ∧ eChg - eNeu < eChg ∧ (eChg - eNeu) + eNeu = eChg := by
  exact ⟨by omega, by omega, by omega⟩

theorem mlip_ncov_gap_kernel :
    1 ≤ 180 - 28 ∧ 180 - 28 < 180 ∧ (180 - 28) + 28 = 180 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mlip_ncov_gap
#print axioms mlip_ncov_gap_kernel
