# Sweep #17665 — Non-Clairvoyant Scheduling with Lossy Preemption (`arXiv:2612.06462`, Cycle #1438)

- **Date:** 2026-12-07
- **Paper:** *Non-Clairvoyant Scheduling with Lossy Preemption*, `arXiv:2612.06462` (`cs.DS`)
- **Contribution:** [#16518 — `contributions/2026-12-07_nonclairvoyant_scheduling_lossy_preemption/NOTE.md`](../contributions/2026-12-07_nonclairvoyant_scheduling_lossy_preemption/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17695` | **Lemma ID:** `LEM-2026-12-07-333316797`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction competitive integral & b-scaling optimization verifier (SHA-256 `d00f8c9070fbd5b42e1f5d5e1f8b9a561839a7bbdea8fae19ebd7f1d79d94165`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Established exact k-norm deterministic competitive lower bound alpha^{1/k} with alpha = ((2-gamma)^{k+1}-1)/(1-gamma) (or k+1 at gamma=1), simplifying to 3-gamma at k=1.
Proved deterministic b-scaling attains competitive factor (b(b-gamma)/(b-1))(k+1)^{1/k}, minimized at b=1+sqrt(1-gamma) to (2-gamma+2 sqrt(1-gamma))(k+1)^{1/k}.
Showed weighted round-robin hits exact (k+1)^{1/k} tightness at lossless gamma=1 while scaling to kill-and-restart at gamma=0.
