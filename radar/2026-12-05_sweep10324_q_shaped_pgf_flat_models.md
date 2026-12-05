# Sweep #10324 — Objectwise PGF Characterization & Flat Model Structures on Q-Shaped Derived Categories (`arXiv:2607.29074`, Cycle #772)

- **Date:** 2026-12-05
- **Paper:** *Flat models for Q-shaped derived categories via PGF objects*, `arXiv:2607.29074` (`Representation Theory, Abelian Model Structures & Q-Shaped Derived Categories`)
- **Contribution:** [#9862 — `contributions/2026-12-05_q_shaped_pgf_flat_models/NOTE.md`](../contributions/2026-12-05_q_shaped_pgf_flat_models/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10354` | **Lemma ID:** `LEM-2026-12-05-333316131`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_q_shaped_pgf_flat_models.py`, `-W error`, 600 exact N-complex/Hovey-cotorsion checks, sha256 `41b693ce8039a008ee86230d64f372e568479693df21d38b71938fd5acde6c6f`) + Lean 4.36.0 (`QShapedPgfFlatModels.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `41b693ce8039a008ee86230d64f372e568479693df21d38b71938fd5acde6c6f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Objectwise PGF criterion (`Theorem thmB`): characterizes PGF functors purely objectwise via left Frobenius pairs.
- Diagram flatness & Q-shaped derived model (`Theorems thmA, thmC`): characterizes flatness via H_{[1]}^q(X)=0 and stalk-flat C_q(X), recovering D_Q(R).
- Cofibrant characterization (`Theorem thmD`): cofibrants are objectwise flat (iff when wgd(R) < infinity), generalizing Gillespie's dg-flat complexes.
