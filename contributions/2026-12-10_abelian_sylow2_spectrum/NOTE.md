# On Recognition by Spectrum for Almost Simple Groups with Abelian Sylow 2-Subgroups (`arXiv:2612.09292`)

- **Cycle:** `#3016` | **Contrib:** `#24531` | **Sweep:** `#27252`
- **Opportunity ID:** `OPP-2026-12-10-27157`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_abelian_sylow2.py`](./verify_abelian_sylow2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43a5ec2bf4a1cea485a1057773b795b81c98be65c86796fca43bb59f11b26a31`
- **Lean 4.36.0 Module:** [`AbelianSylow2Spectrum.lean`](./AbelianSylow2Spectrum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact associativity and identity for the block-matrix semidirect extension M(v,u,A,w) eq:e:mult, Steinberg normalizer midpoint equations eq:e:norm, and L_2(q) spectrum order identities t:rec / t:solv.

- Verified 3 exact-Q suites covering M(v,u,A,w) group associativity over M_2(Q), Steinberg cocycle linear conservation, and odd-prime solvable spectrum orders
- Formalized 20 Init-only Lean 4.36.0 theorems including m_group_w_assoc, steinberg_norm_mid1, and l2q_diff_of_squares (ALL_ZERO_BAD)
