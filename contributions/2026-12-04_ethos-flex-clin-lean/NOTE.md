# ETHOS-flex: Autoregressive Generation of Irregular, Mixed-Type Clinical Event Sequences: Constructive Lean 4 Universal Clinical-Timeline Monotonicity proving accumulating non-negative irregular inter-event intervals `dt1, dt2, dt3` from admission time `t0` yields strictly ordered patient event timestamps `t0 <= t0 + dt1 <= t0 + dt1 + dt2 <= t0 + dt1 + dt2 + dt3`

- **Original Paper:** Patrick Tirler (1), Paul Elbers (2), Patrick Rockenschaub (1) ((1) Medical University of Innsbruck, Innsbruck, Austria, (2) Amsterdam UMC, Vrije Universiteit Amsterdam, Amsterdam, The Netherlands), [arXiv:2612.05255](https://arxiv.org/abs/2612.05255)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24433454323d4686`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ethos_flex_clin.py`](src/verify_ethos_flex_clin.py), [`lean/EthosFlexClin.lean`](lean/EthosFlexClin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patrick Tirler (1), Paul Elbers (2), Patrick Rockenschaub (1) ((1) Medical University of Innsbruck, Innsbruck, Austria, (2) Amsterdam UMC, Vrije Universiteit Amsterdam, Amsterdam, The Netherlands) ([arXiv:2612.05255](https://arxiv.org/abs/2612.05255), *ETHOS-flex: Autoregressive Generation of Irregular, Mixed-Type Clinical Event Sequences*) study ETHOS-flex: Autoregressive Generation of Irregular, Mixed-Type Clinical Event Sequences.

## Our Verified Contribution

1. **Universal Clinical-Timeline Monotonicity proving accumulating non-negative irregular inter-event intervals `dt1, dt2, dt3` from admission time `t0` yields strictly ordered patient event timestamps `t0 <= t0 + dt1 <= t0 + dt1 + dt2 <= t0 + dt1 + dt2 + dt3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ETHOS-flex Irregular Clinical Event-Sequence Chronological Cumulation Identity) (Python `0/0/0`, `24433454323d4686`):** exact-Q/integer verification.
