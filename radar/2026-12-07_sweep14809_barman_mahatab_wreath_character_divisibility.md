# Sweep #14809 — Barman-Mahatab (arXiv:2611.24860): Character Table Divisibility of Wreath Products G wr S_N (`arXiv:2611.24860`, Cycle #1252)

- **Date:** 2026-12-07
- **Paper:** *Divisibility of Character Values of Wreath Products of Symmetric Groups*, `arXiv:2611.24860` (`math.CO`)
- **Contribution:** [#13846 — `contributions/2026-12-07_barman_mahatab_wreath_character_divisibility/NOTE.md`](../contributions/2026-12-07_barman_mahatab_wreath_character_divisibility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14839` | **Lemma ID:** `LEM-2026-12-07-333316611`
- **Verification:** **CLEAN PASS** — verify_barman_mahatab_wreath_character_divisibility.py PASS 454/454 + BarmanMahatabWreathChars.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `9d5ad5a99d284cbdd70cc3e961a9c15ea3810018ef5472666e7ca50ce0ab3219`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact k-multipartition convolution identity p_k(N) = sum p(a)*p_{k-1}(N-a) up to k=6, N<=25 and exact enumeration agreement for k<=3.
Constructed full integer character tables of Weyl B_N = (Z/2Z) wr S_N (N=2..5) via rim-hook Murnaghan-Nakayama, verifying exact class-size sums and complete row/column orthogonality.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for wreath order step recurrence, |B_N| = 2|D_N|, B_N/D_N concrete orders N<=4, and t-core divisibility.
