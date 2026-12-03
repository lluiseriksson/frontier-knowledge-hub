# Fermionic Cohomology QMA_1-Completeness on a Line: Constructive Lean 4 Supersymmetric Hodge Energy, Kernel Theorem ker(H) = ker(Q) cap ker(Q*) & Commutation HQ = QH

- **Original Paper:** Yibin Wang, [arXiv:2612.00956](https://arxiv.org/abs/2612.00956)
- **Date (UTC):** 2026-12-03T02:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eada5be04a041831`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free `[]`)
- **Files:** [`src/verify_fermionic_cohomology.py`](src/verify_fermionic_cohomology.py), [`lean/FermionicCohomology.lean`](lean/FermionicCohomology.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yibin Wang ([arXiv:2612.00956](https://arxiv.org/abs/2612.00956), *The Fermionic Cohomology Problem Is `QMA_1`-Complete on a Line*) proves that deciding whether a local nilpotent fermionic supercharge `Q` (`Q^2 = 0`) has nonzero cohomology — equivalently, whether the supersymmetric Hodge Hamiltonian `H = Q Q^* + Q^* Q` has a zero-energy state — is `QMA_1`-complete already on a 1D line.

## Our Verified Contribution

1. **Abstract Supersymmetric Hodge Energy, Kernel Theorem, Supercharge Commutation & 2-Mode Blockade Witness (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free `[]`):** Over any abstract supersymmetric inner-product space `SUSYSpace V` with `Q^2 = 0`: (a) proves `⟨v, H v⟩ = ‖Q* v‖^2 + ‖Q v‖^2 >= 0`; (b) proves the exact Hodge kernel theorem `H v = 0 <-> (Q v = 0 ∧ Q* v = 0)`; (c) proves zero-axiom (`[]`) commutation `H Q = Q H` and `H Q* = Q* H`; and (d) certifies the 2-mode fermionic blockade chain `Q = c_0^† (1 - n_1)` (`Q^2=0`, 2D zero-energy cohomology).
2. **192-Check 3-Mode Fock-Space Supercharge Audit (Python `0/0/0`):** Explicitly builds Jordan–Wigner fermion creation operators on 8D Fock space and audits 3 nilpotent supercharges (`free`, `blockade`, `switched`) across 192 exact energy and kernel checks.
