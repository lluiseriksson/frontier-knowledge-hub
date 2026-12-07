# Sweep #17671 — Maximum Edge Bound for Simple Solid Bricks (`arXiv:2612.07227`, Cycle #1444)

- **Date:** 2026-12-07
- **Paper:** *The Maximum Size of Simple Solid Bricks*, `arXiv:2612.07227` (`math.CO`)
- **Contribution:** [#16524 — `contributions/2026-12-07_maximum_size_simple_solid_bricks/NOTE.md`](../contributions/2026-12-07_maximum_size_simple_solid_bricks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17701` | **Lemma ID:** `LEM-2026-12-07-333316803`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact 3-connected solid brick families W_k, B_k, D_k verifier (SHA-256 `cc1aa1acdec21eaa2a373a613a927329ab228320ead45a44768d414cd12f6c33`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Resolved Murty's Conjecture proving every simple solid brick of order n has at most 2n-2 edges, attained by odd wheels W_k, K4-capped cylinders B_k, and chorded Mobius ladders D_k.
Resolved Lucchesi-Murty's question negatively: 2|E| <= 4n-4 < 4n implies average degree < 4, so no 4-connected solid brick exists.
Proved every simple solid brick has >= 4 cubic vertices, achieving equality iff |E|=2n-2 and Delta(G)<=4 (attained by B_k).
