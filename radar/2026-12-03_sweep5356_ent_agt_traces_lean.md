# Sweep #5356 — Evaluating Enterprise Agents From the Traces They Leave: Constructive Lean 4 Universal Execution-Trace Span Conservation proving recorded enterprise trace spans `nTot` split into succeeded tool spans `nOk` and failed/retried spans `nErr` (`nOk + nErr = nTot`) satisfy `nOk <= nTot ∧ nTot - nOk = nErr` (`arXiv:2612.05459`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Lorenzo Antonelli, Negar Arabzadeh, Mert Cemri, Andrea Ermellino, Emmanuele Lacavalla, Leonardo Martini, Andrea Rossi, Stella Rubini, Fabrizio Silvestri, Gabriele Tolomei, Fabian Triefenbach, Shuyi Yang ([arXiv:2612.05459](https://arxiv.org/abs/2612.05459))
- **Contribution:** `contributions/2026-12-04_ent-agt-traces-lean` (#5192)
- **Verification:** Python `0/0/0` (`8b2bed5bcc1e6fb3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Execution-Trace Span Conservation proving recorded enterprise trace spans `nTot` split into succeeded tool spans `nOk` and failed/retried spans `nErr` (`nOk + nErr = nTot`) satisfy `nOk <= nTot ∧ nTot - nOk = nErr` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Enterprise Agent Execution-Trace Span-Outcome Conservation) (`0/0/0`):** exact arithmetic audit (`8b2bed5bcc1e6fb3`).
