# A Framework for Composing Pebbling Strategies in Clean-Ancilla Reversible Synthesis: Constructive Lean 4 Universal Bennett compute-uncompute gate accounting proving uncomputing clean ancillas doubles positive subcircuit cost (`1 <= C -> C + C = 2 * C ∧ C < 2 * C`)

- **Original Paper:** Kento Ueda, [arXiv:2612.00850](https://arxiv.org/abs/2612.00850)
- **Date (UTC):** 2026-12-04T07:17:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c1039b779954a8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pebble_rev_synth.py`](src/verify_pebble_rev_synth.py), [`lean/PebbleRevSynth.lean`](lean/PebbleRevSynth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kento Ueda ([arXiv:2612.00850](https://arxiv.org/abs/2612.00850), *A Framework for Composing Pebbling Strategies in Clean-Ancilla Reversible Synthesis*) study A Framework for Composing Pebbling Strategies in Clean-Ancilla Reversible Synthesis.

## Our Verified Contribution

1. **Universal Bennett compute-uncompute gate accounting proving uncomputing clean ancillas doubles positive subcircuit cost (`1 <= C -> C + C = 2 * C ∧ C < 2 * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clean-Ancilla Reversible-Pebbling Compute-Uncompute Doubling Law) (Python `0/0/0`, `9c1039b779954a8b`):** exact-Q/integer verification.
