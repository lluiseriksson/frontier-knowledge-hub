# Upper Complex Interpolation vs Gagliardo Closure: Zero-Axiom Lean 4 Closure-Lattice Separation Criteria & Midpoint AM-GM Rigidity

- **Original Paper:** Moritz Egert, Benjamin W. Kosmala & Sven T. Lauterbach, [arXiv:2612.02060](https://arxiv.org/abs/2612.02060)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13fc4b83f492a29f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gagliardo_closure.py`](src/verify_gagliardo_closure.py), [`lean/GagliardoClosure.lean`](lean/GagliardoClosure.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moritz Egert, Benjamin W. Kosmala, and Sven T. Lauterbach ([arXiv:2612.02060](https://arxiv.org/abs/2612.02060), *The upper complex method of interpolation is not the Gagliardo closure of the lower one*) resolve Lozanovskiĭ's 1976 problem by constructing a regular Banach couple whose lower complex interpolation space is not Gagliardo closed and whose Gagliardo closure is strictly smaller than the upper complex space.

## Our Verified Contribution

1. **Zero-Axiom Gagliardo Closure Lattice Metatheory & Midpoint AM-GM Rigidity (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** closure-operator laws: `Clos A` is Gagliardo-closed, minimal among closed supersets of `A`, and exact strict separation criteria (`∃ x, B x ∧ ¬Clos A x → Clos A ≠ B` and `∃ y, Clos A y ∧ ¬A y → ¬IsGagliardoClosed A`); and (b) exact midpoint `θ = 1/2` AM-GM identity `(a + b)^2 - 4 a b = (a - b)^2 >= 0` with equality iff `a = b`.
2. **481-Check Moore/Gagliardo Closure-Lattice & AM-GM Audit (Python `0/0/0`):** Audits 256 finite Moore-family closure laws with an explicit strict `A ⊊ Clos(A) ⊊ B` witness plus 225 AM-GM rigidity checks.
