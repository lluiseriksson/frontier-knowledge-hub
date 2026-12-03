# Topological (Semi-)Galois Theory for Local Heyting Algebras: Zero-Axiom Lean 4 Proofs of Complement Collapse, Penultimate Uniqueness & Idempotent Retract <-> Green's D-Equivalence

- **Original Paper:** Lingyuan Ye, [arXiv:2612.01438](https://arxiv.org/abs/2612.01438)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e8012970ec8154c`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_local_heyting_galois.py`](src/verify_local_heyting_galois.py), [`lean/LocalHeytingGalois.lean`](lean/LocalHeytingGalois.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lingyuan Ye ([arXiv:2612.01438](https://arxiv.org/abs/2612.01438), *Topological (semi-)Galois theory for local Heyting algebras*) identifies the Ghilardi–Zawadowski `K`-topos with `Cont(End(H))` for the Fraïssé limit `H` of finite local Heyting algebras, classifying the 3 countable points `{2, H_*, H}` (`Proposition prop:fraisse-as-a-point`, distinguishing the penultimate element) and deducing exactly 3 Green's classes of idempotents in `End(H)`.

## Our Verified Contribution

1. **Zero-Axiom Local Heyting Structure, Penultimate Uniqueness, Idempotent Retract <-> Green's `D`-Class & `Up(V_3)` Cert (Lean 4):** Proves with **ZERO axioms (`[]`)** that in EVERY local Heyting algebra, proper elements form a join-ideal, `{0, 1}` are the ONLY complemented elements (direct indecomposability), and any penultimate element `p` is unique with `x -> p = 1` for all `x != 1`; proves the exact equivalence between isomorphic idempotent retracts `Fix(e) ~= Fix(f)` and Green's `D`-equivalence in `End(X)`; AND certifies `Up(V_3)` in Lean's kernel (`0 Classical.choice`)!
2. **10 Rooted Kripke Posets & Complete `End(Up(V_3))` Retract/Green-`D` Audit (Python `0/0/0`):** Builds `Up(P)` for `10` rooted Kripke frames (`|Up| = 2..11`), confirming locality, unique penultimate `P \ {0}`, and `|Comp| = 2` on all 10, plus enumerates `End(Up(V_3))` confirming `9/9` idempotent pairs satisfy the exact retract-iso <-> Green's `D` correspondence.
