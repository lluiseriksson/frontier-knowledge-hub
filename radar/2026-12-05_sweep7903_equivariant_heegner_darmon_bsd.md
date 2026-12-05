# Sweep #7903 — Equivariant Heegner Darmon BSD (`arXiv:2611.34704`, Cycle #561)

- **Date:** 2026-12-05
- **Paper:** *On the Equivariant Heegner Point Main Conjecture and Refined Conjectures of Birch--Swinnerton-Dyer Type*, `arXiv:2611.34704` (`Algebraic Number Theory / Iwasawa Theory / Elliptic Curves`)
- **Contribution:** [#7635 — `contributions/2026-12-05_equivariant_heegner_darmon_bsd/NOTE.md`](../contributions/2026-12-05_equivariant_heegner_darmon_bsd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7933` | **Lemma ID:** `LEM-2026-12-05-333315921`
- **Verification:** **CLEAN PASS** — verify_equivariant_heegner_darmon_bsd.py + EquivariantHeegnerDarmonBSD.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `b1595f3af542567d3b23b81fb93fd3e651d5f6e6627e616e9c4abadfdbc183b4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Darmon cofactor regulator invariance A*adj(A^T M A)*A^T == adj(M) across GL_2(Z) & GL_3(Z) transforms (det = +-1) and Z/p^k Z[G] augmentation ideal filtration I^k/I^{k+1} for C_p, C_{p^2}.
Proved exact derived vanishing order identity r - 1 + (|r^+ - r^-| - 1) = 2*(max(r^+, r^-) - 1) and confirmed boundary behavior at |r^+ - r^-| <= 1 explaining non-exceptional indefinite rank restrictions.
Constructed and verified orthogonal prime-to-p character idempotents e_chi in (Z/7^3 Z)[C_3], (Z/11^2 Z)[C_5], (Z/13^2 Z)[C_3,C_4] plus Bertolini-Darmon inert/split L_p factor identities.
