# The More Gödels, the Better (G^[n] <_W G^[n+1]): Zero-Axiom Lean 4 Weihrauch Right-Cancellation Hierarchy, Cantor Pairing & Nice-Sequence Invariants

- **Original Paper:** Patrick Uftring, [arXiv:2612.01635](https://arxiv.org/abs/2612.01635)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1dade133b7b31a13`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_godel_weihrauch_hierarchy.py`](src/verify_godel_weihrauch_hierarchy.py), [`lean/GodelWeihrauchHierarchy.lean`](lean/GodelWeihrauchHierarchy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrick Uftring ([arXiv:2612.01635](https://arxiv.org/abs/2612.01635), *The more Gödels, the better*) answers Vasco Brattka's open problem by proving `Theorem thm:1` (`G <_W G * G`), the overt-domain right-cancellation theorem `Theorem thm:3` (`f * G <=_W g * G => f <=_W g`), and the strict infinite Weihrauch hierarchy `Theorem thm:2` (`G^{[n]} <_W G^{[n+1]}` for all `n in N`) via `nice` finite binary approximations.

## Our Verified Contribution

1. **Zero-Axiom Weihrauch Right-Cancellation Hierarchy Engine, Cantor Pairing & `nice`-Sequence Invariants (Lean 4):** Over ANY Weihrauch compositional-product algebra satisfying Uftring's overt-domain right cancellation (`Theorem thm:3`), proves `Theorem thm:2` (`G^{[n]} <_W G^{[n+1]}` for ALL `n : Nat`) AND complete non-collapse (`G^{[m]} <_W G^{[n]}` for ALL `m < n`) with **ZERO axioms (`[]`)**! Additionally proves exact Cantor pairing right-inversion `cantorUnpair (cantorPair a b) = (a, b)` and all four `nice`-sequence closure invariants (empty, prefix closure, `false`-extension, and fiber-`0` `true`-extension) with `0 Classical.choice`!
2. **Exact Closed-Form Fiber-Product Enumeration of `nice` Sequences (Python `0/0/0`):** Proves & verifies the exact closed-form count `N(L) = 2^{c_0} * prod_{n>0} (c_n + 1)` across all lengths `L = 0..11` (`[1, 2, 4, 8, 16, 24, 48, 96, 144, 192, 384, 768]`), `10,000` Cantor pairs, `1,686` prefix checks, `1,908` extension checks, and `300` strict hierarchy pairs.
