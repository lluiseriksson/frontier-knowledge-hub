# Sweep #6506 — Neurosymbolic Protein Annotation by Generalist LLMs (`arXiv:2611.28529`, Cycle #474)

- **Date:** 2026-12-05
- **Paper:** *General-purpose language models are neurosymbolic reasoners able to annotate proteins from sequence*, `arXiv:2611.28529` (`q-bio.QM / cs.AI`)
- **Contribution:** [#6293 — `contributions/2026-12-05_neurosymbolic_protein_annotation/NOTE.md`](../contributions/2026-12-05_neurosymbolic_protein_annotation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6531` | **Lemma ID:** `LEM-2026-12-05-333315834`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `14dbebaf02f3a89723f734ff97464a03295122e84144ff3df8277e82cc360e40`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified tab:positions (57/60 Fable 5.2, 47/60 Opus 5.5 & Neon) and exact Fisher decoy contingency p < 10^-26 (Fable 5.2: 3/58 vs 58/58 decoys) and p < 10^-21 (Opus 5.5).
Reconstructed exact rational 136-cutpoint numerators & thinking splits across all 6 rows of tab:next (22/38 + 12/98 = 34/136 for Fable low; 16/43 + 10/93 = 26/136 for Opus 5.5 high).
Re-aggregated all 12 unmatched entries in tab:perprotein confirming exact contact means (36.6%, 19.0%, 28.4%) and proved 20 zero-axiom Lean 4.36.0 theorems.
