# Sweep #10377 — Side-Length-2 Binary Multicomplex Presentations for All K_n & Z/8Z Devissage Obstruction (`arXiv:2605.28461`, Cycle #825)

- **Date:** 2026-12-05
- **Paper:** *On presentations of K-groups by generators and relations*, `arXiv:2605.28461` (`Higher Algebraic K-Theory, Grayson Binary Multicomplexes & Quillen Devissage`)
- **Contribution:** [#9915 — `contributions/2026-12-05_kock_grayson_multicomplex_k_groups/NOTE.md`](../contributions/2026-12-05_kock_grayson_multicomplex_k_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10407` | **Lemma ID:** `LEM-2026-12-05-333316184`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kock_grayson_multicomplex_k_groups.py`, `-W error`, 22 exact Z/8Z-binary-sequence/cube-complex checks, sha256 `b4dd884e3d06ff4dfe0b10bf3cf8dfe1010fad2648bc874137d4432ff094c67b`) + Lean 4.36.0 (`KockGraysonMulticomplexKGroups.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b4dd884e3d06ff4dfe0b10bf3cf8dfe1010fad2648bc874137d4432ff094c67b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Side-length-2 theorem (Theorem thm:short-complexes): generalizes Kasprowski-Winges-Kock from K_1 to all K_n (n>=1) via n-directional Grayson shortening.
- Explicit higher K-relations: identifies involution j-ladders R_1 + ... + R_n as a complete generating set of relations on [0,2]^n cubes.
- Algebraic devissage frontier (Corollary & Example over Z/8Z): resolves semisimple surjectivity up to length 6 outside the sharp C2(+)C4 => C2(+)C8(+)C4 => C2(+)C4 sequence.
