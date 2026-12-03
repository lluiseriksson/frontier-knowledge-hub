# Tetrahedron Small Quantum Group: 100% Zero-Axiom Lean 4 Tetrahedron Quandle Axioms, 72-Dim Nichols Palindromic Hilbert Series & Lemma lem:p-fusion-compat

- **Original Paper:** Juan David Ferreira & Agustín García Iglesias, [arXiv:2612.00259](https://arxiv.org/abs/2612.00259)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2530964aa1ddf29`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_tetrahedron_nichols_72.py`](src/verify_tetrahedron_nichols_72.py), [`lean/TetrahedronNicholsRack.lean`](lean/TetrahedronNicholsRack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan David Ferreira and Agustín García Iglesias ([arXiv:2612.00259](https://arxiv.org/abs/2612.00259), *On the structure of simple and Verma modules for the tetrahedron small quantum group*) study simple and Verma modules for the Drinfeld double of the 72-dimensional Nichols algebra `B(T, -1)` attached to the tetrahedron rack `T`, showing palindromic Hilbert series (`thm:main`) and braided-equivalence fusion compatibility (`Lemma lem:p-fusion-compat`).

## Our Verified Contribution

1. **100% Zero-Axiom (`3/3 []`) Tetrahedron Rack, 72-Dim Nichols Palindromicity & `lem:p-fusion-compat` (Lean 4):** Proves with **ZERO axioms (`[]`)**: (a) all tetrahedron quandle/rack axioms (`x ▷ x = x`, order-3 cycles `(x ▷ ·)^3 = id`, and all 64 self-distributivity triples `x ▷ (y ▷ z) = (x ▷ y) ▷ (x ▷ z)`); (b) exact 72-dimensional Nichols Hilbert polynomial `H_72(t) = (1+t)^2(1+t+t^2)^2(1+t^2) = [1,4,9,14,16,14,9,4,1]` (sum `72`, palindromic); AND (c) universal `Lemma lem:p-fusion-compat` (`N_{p(i),p(j)}^k = N_{i,j}^{p^{-1}(k)}`)!
2. **Rack Self-Distributivity, `|Aut(T)| = 12` (`A_4`) & 768-Check Fusion Compatibility Audit (Python `0/0/0`):** Exhaustively audits all 64 rack triples, exact `H_72` palindromicity, `|Aut(T)| = 12`, and all `768` `lem:p-fusion-compat` identities across `Aut(T)`.
