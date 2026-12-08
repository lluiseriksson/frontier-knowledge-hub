# Sweep #18720 — REMMI Query-Time Event Assembly, Weighted RRF & Weak/Strong Agent Mode Flip (`arXiv:2612.09750`, Cycle #1603)

- **Date:** 2026-12-08
- **Paper:** *Equip, Don't Replace: Query-Time Memory Organisation with Retrieval as a Tool*, `arXiv:2612.09750` (`Agentic Memory Systems, Hybrid Retrieval & Tool Use (cs.CL, cs.IR)`)
- **Contribution:** [#17453 — `contributions/2026-12-08_remmi_tool_memory_org/NOTE.md`](../contributions/2026-12-08_remmi_tool_memory_org/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18750` | **Lemma ID:** `LEM-2026-12-08-333316962`
- **Verification:** **CLEAN PASS** — python -W error verify_remmi_tool_memory_org.py -> CHECKS=13/13, OVERALL: ALL PASS; lean -DwarningAsError=true RemmiToolMemoryOrg.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b76c56e7fd303d8d81429a1bd2dbea8c9414a4273be08ee64bdf4136f55fbe53`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q weighted 4-channel Reciprocal Rank Fusion (Metadata, BM25, Dense, CLIP) verification confirming rank monotonicity and visual-router lift
Exact ATM-Bench Hard (n=31) mode-flip & efficiency verification: REMMI 49.8 QS (+17.0, 225k vs 321k tok/pt -> ~30% savings) surpasses frozen-retriever Oracle ceiling (40.1)
Exact paired bootstrap partition conservation checks summing to n=31 for both weak REMMI-Scaffold (13+4+14=31, 30.5 QS) and strong REMMI (13+3+15=31)
