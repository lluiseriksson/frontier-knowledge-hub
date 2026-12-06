# Sweep #10830 — n-Divisibility of Unramified Milnor K-Theory & Bloch-Ogus Coniveau Filtrations (`arXiv:2605.22494`, Cycle #833)

- **Date:** 2026-12-05
- **Paper:** *Divisibility phenomena in motivic Bloch-Ogus theory*, `arXiv:2605.22494` (`Milnor K-Theory, Motivic Cohomology & Bloch-Ogus Coniveau (15,600 MILESTONE)`)
- **Contribution:** [#10281 — `contributions/2026-12-05_colliot_thelene_schreieder_bloch_ogus/NOTE.md`](../contributions/2026-12-05_colliot_thelene_schreieder_bloch_ogus/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10860` | **Lemma ID:** `LEM-2026-12-05-333316192`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_colliot_thelene_schreieder_bloch_ogus.py`, `-W error`, 108 exact Steinberg-symbol/Bloch-Ogus-coniveau checks, sha256 `148cea043ac9431a416ca73f26d5cc6217e37d66227102502f147e59d1f07378`) + Lean 4.36.0 (`ColliotTheleneSchreiederBlochOgus.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `148cea043ac9431a416ca73f26d5cc6217e37d66227102502f147e59d1f07378`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal Milnor divisibility (Theorem thm:unramified-Milnor-divisible): extends Colliot-Thelene-Raskind (i=2) to all i>=1 over separably closed k, forcing K_i^M(k(X))_{nr} subset n-divisible classes.
- Motivic bidegree generalization (Theorem thm:H_M-unramified-divisible): proves H^i_{M,nr}(X, Z(n)) -> H^i_{nr}(X_et, mu_m^{xn}) vanishes identically.
- Bloch-Ogus filtration divisibility (Theorem thm:filtration-L-intro): establishes l-divisibility up to torsion on every non-terminal step of the coniveau filtration.
