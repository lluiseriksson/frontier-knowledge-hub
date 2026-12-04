# PsyCogSim: Creating and Evaluating Psychiatry Interview Transcript Generation using Cognitive Model based Synthetic Patient Simulation: Constructive Lean 4 Universal Clinical-Dialogue Turn Alternation Bound proving alternating clinician turns `nDoc` and simulated-patient turns `nPat` with `nPat <= nDoc <= nPat + 1` and `nDoc + nPat = nTot` enforce `2 * nPat <= nTot ∧ nTot <= 2 * nDoc`

- **Original Paper:** Akshaj Sachdeva, Jeffrey LeDue, Federico Bolanos, Joseph Tham, Timothy H. Murphy, [arXiv:2612.04775](https://arxiv.org/abs/2612.04775)
- **Date (UTC):** 2026-12-04T18:59:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`994ca18148441bcc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_psycogsim_int.py`](src/verify_psycogsim_int.py), [`lean/PsycogsimInt.lean`](lean/PsycogsimInt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akshaj Sachdeva, Jeffrey LeDue, Federico Bolanos, Joseph Tham, Timothy H. Murphy ([arXiv:2612.04775](https://arxiv.org/abs/2612.04775), *PsyCogSim: Creating and Evaluating Psychiatry Interview Transcript Generation using Cognitive Model based Synthetic Patient Simulation*) study PsyCogSim: Creating and Evaluating Psychiatry Interview Transcript Generation using Cognitive Model based Synthetic Patient Simulation.

## Our Verified Contribution

1. **Universal Clinical-Dialogue Turn Alternation Bound proving alternating clinician turns `nDoc` and simulated-patient turns `nPat` with `nPat <= nDoc <= nPat + 1` and `nDoc + nPat = nTot` enforce `2 * nPat <= nTot ∧ nTot <= 2 * nDoc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PsyCogSim Clinical Interview Turn-Alternation Conservation) (Python `0/0/0`, `994ca18148441bcc`):** exact-Q/integer verification.
