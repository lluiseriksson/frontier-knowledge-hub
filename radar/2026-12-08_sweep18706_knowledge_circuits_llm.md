# Sweep #18706 — Depth-Misalignment Dichotomy & Node-Persistent Circuits in LLM Knowledge Editing (`arXiv:2612.09775`, Cycle #1589)

- **Date:** 2026-12-08
- **Paper:** *Knowledge Circuits for Knowledge Manipulation in Large Language Models*, `arXiv:2612.09775` (`Mechanistic Interpretability, Knowledge Editing & Multi-Hop Reasoning (cs.CL, cs.AI)`)
- **Contribution:** [#17439 — `contributions/2026-12-08_knowledge_circuits_llm/NOTE.md`](../contributions/2026-12-08_knowledge_circuits_llm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18736` | **Lemma ID:** `LEM-2026-12-08-333316948`
- **Verification:** **CLEAN PASS** — python -W error verify_knowledge_circuits_llm.py -> CHECKS=14/14, OVERALL: ALL PASS; lean -DwarningAsError=true KnowledgeCircuitsLlm.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `899c39b0e6d3ce694b1075b20d5f23f85a660c181fe7e81b8440820f4dee8add`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact discrete two-hop Transformer simulation proving why late hop-1 edits leave stale bridge e2 despite passing single-hop tests, while early hop-2 edits fail key gating before e2 emerges
Exact Q rank-1 ROME least-squares update Delta = ((v* - W k*)/||k*||^2) k*^T preserving arbitrary orthogonal keys k_perp identically while mapping k* -> v*
Exact circuit stability Jaccard comparison showing >80% node locus persistence across SFT/CPT/RL vs ~53% edge plasticity in intensive CPT/RL runs
