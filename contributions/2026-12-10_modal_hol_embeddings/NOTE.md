# Sound and Complete Calculi for Deep and Shallow Embeddings of Modal Logics in HOL (`arXiv:2612.08781`)

- **Cycle:** `#3204` | **Contrib:** `#25459` | **Sweep:** `#28330`
- **Opportunity ID:** `OPP-2026-12-10-28235`
- **Domain:** `Logic in Computer Science / Logic (cs.LO; math.LO)`
- **Python Verifier (`-W error`):** [`verify_modal_hol_embeddings.py`](./verify_modal_hol_embeddings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=17e3dda404757d4f84fa731088314dad76caa08a2124d70985688ab5b3c26399`
- **Lean 4.36.0 Module:** [`ModalHolEmbeddings.lean`](./ModalHolEmbeddings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive K-axiom validity across all 16 two-world Kripke frames lem:schemasound, reflexive/transitive correspondence for T and 4 thm:faithful, and exact S5 (=2) / KD45 (=4) frame counts.

- Verified 3 exhaustive finite-frame suites confirming axiom K on all 16 relations, exact T/4 correspondence, and Bell_2 = 2 equivalence vs 4 KD45 frames
- Formalized 20 Init-only Lean 4.36.0 theorems including kripke_k_sound, s5_refl_symm_trans_implies_eucl, and public_announcement_conj (ALL_ZERO_BAD)
