# Sweep #10300 — Heart of Chow Weight Structure on KGL-Modules Equals K_0-Motives (`arXiv:2608.15235`, Cycle #748)

- **Date:** 2026-12-05
- **Paper:** *K_0-motives and the Chow weight-heart*, `arXiv:2608.15235` (`Motivic K-Theory, Chow Weight Structures & K_0-Motives`)
- **Contribution:** [#9838 — `contributions/2026-12-05_k0_motives_chow_weight/NOTE.md`](../contributions/2026-12-05_k0_motives_chow_weight/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10330` | **Lemma ID:** `LEM-2026-12-05-333316107`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_k0_motives_chow_weight.py`, `-W error`, 227 exact Koszul-Tor/Bondarko-weight/G0-localization checks, sha256 `5fe14117563ccbff8b031bb637fb722269016e8cc4272a3f725f0bed614e506a`) + Lean 4.36.0 (`K0MotivesChowWeight.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5fe14117563ccbff8b031bb637fb722269016e8cc4272a3f725f0bed614e506a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Mixed-characteristic Chow weight-heart (`Theorem thm:main`): upgrades Bondarko-Luzgarev's weight structure to match Gillet-Soule's K_0-motives KM(S)[P^{-1}].
- Borel-Moore KGL-motives (`Theorem thm:Grep`): identifies Borel-Moore K-motives over regular base schemes with algebraic G-theory.
- Explicit G_0 product formulas (`Lemma lm:Tortens`): expresses intersection products explicitly via Tor-operations over regular rings.
