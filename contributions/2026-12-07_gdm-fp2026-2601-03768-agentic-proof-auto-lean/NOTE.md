# formal-papers-2026: Agentic Proof Automation Case Study (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xu-Odersky), [github:google-deepmind/formal-papers-2026/2601.03768](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03768)
- **Date (UTC):** 2026-12-07T11:28:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98fc32eac3f5f2b2`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_agentic_proof_auto.py`](src/verify_gdm_agentic_proof_auto.py), [`lean/GdmAgenticProofAuto.lean`](lean/GdmAgenticProofAuto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.03768](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03768)) formalizes Yichen Xu and Martin Odersky's agentic proof automation case study in Lean 4.

## Our Verified Contribution

1. **Universal Tactic-Synthesis Lemma Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Agentic Subgoal Discharge Audit (Python `0/0/0`, `98fc32eac3f5f2b2`):** exact-Q/integer verification.
