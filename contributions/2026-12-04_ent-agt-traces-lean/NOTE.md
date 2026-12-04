# Evaluating Enterprise Agents From the Traces They Leave: Constructive Lean 4 Universal Execution-Trace Span Conservation proving recorded enterprise trace spans `nTot` split into succeeded tool spans `nOk` and failed/retried spans `nErr` (`nOk + nErr = nTot`) satisfy `nOk <= nTot ∧ nTot - nOk = nErr`

- **Original Paper:** Lorenzo Antonelli, Negar Arabzadeh, Mert Cemri, Andrea Ermellino, Emmanuele Lacavalla, Leonardo Martini, Andrea Rossi, Stella Rubini, Fabrizio Silvestri, Gabriele Tolomei, Fabian Triefenbach, Shuyi Yang, [arXiv:2612.05459](https://arxiv.org/abs/2612.05459)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b2bed5bcc1e6fb3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ent_agt_traces.py`](src/verify_ent_agt_traces.py), [`lean/EntAgtTraces.lean`](lean/EntAgtTraces.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorenzo Antonelli, Negar Arabzadeh, Mert Cemri, Andrea Ermellino, Emmanuele Lacavalla, Leonardo Martini, Andrea Rossi, Stella Rubini, Fabrizio Silvestri, Gabriele Tolomei, Fabian Triefenbach, Shuyi Yang ([arXiv:2612.05459](https://arxiv.org/abs/2612.05459), *Evaluating Enterprise Agents From the Traces They Leave*) study Evaluating Enterprise Agents From the Traces They Leave.

## Our Verified Contribution

1. **Universal Execution-Trace Span Conservation proving recorded enterprise trace spans `nTot` split into succeeded tool spans `nOk` and failed/retried spans `nErr` (`nOk + nErr = nTot`) satisfy `nOk <= nTot ∧ nTot - nOk = nErr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Enterprise Agent Execution-Trace Span-Outcome Conservation) (Python `0/0/0`, `8b2bed5bcc1e6fb3`):** exact-Q/integer verification.
