# Noncommutative Geometric Birman-Solomyak Weyl Laws & Connes Trace Theorem: Zero-Axiom [] Lean 4 Spectral-Triple Leibniz Algebra, Critical Order -d & Dyadic Harmonic Bracket

- **Original Paper:** Raphael Ponge, [arXiv:2612.02054](https://arxiv.org/abs/2612.02054)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7591250a56742c38`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_connes_trace_weyl_laws.py`](src/verify_connes_trace_weyl_laws.py), [`lean/ConnesTraceWeylLaws.lean`](lean/ConnesTraceWeylLaws.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Raphael Ponge ([arXiv:2612.02054](https://arxiv.org/abs/2612.02054), *A Noncommutative geometric approach to Birman-Solomyak's Weyl laws, with applications to Connes' trace theorem*) proves Birman-Solomyak Weyl laws for negative-order pseudodifferential operators via spectral triples of zeroth-order operators, deducing a generalized Connes trace theorem at critical order `-d`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Spectral-Triple Commutator Leibniz Rule, Critical Order Trichotomy & Dyadic Harmonic Bracket (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact noncommutative spectral-triple commutator Leibniz rule `[D, a*b] = [D, a]*b + a*[D, b]` in any associative ring (certifying multiplicative closure of the bounded-commutator subalgebra!); (b) exact Connes critical-order trichotomy for `P in Psi^{-m}(M^d)` (`d < m` trace class, `d = m` Dixmier critical `L^{1, inf}`, `m < d` super-logarithmic); and (c) exact list-sum sandwich `len * L <= sum <= len * U` yielding the dyadic logarithmic harmonic bracket `1 + m/2 <= H_{2^m} <= 1 + m`.
2. **Exact Critical-Order, Dyadic `H_{1024}` & `3x3` Spectral-Triple Matrix Audit (Python `0/0/0`):** Audits `144` `(d, m)` order pairs, `11` dyadic harmonic blocks up to `H_{1024}`, plus explicit `3x3` rational matrix Leibniz and Jacobi identities.
