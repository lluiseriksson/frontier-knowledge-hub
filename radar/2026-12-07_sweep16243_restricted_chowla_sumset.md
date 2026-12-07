# Sweep #16243 — Restricted Sumset Analogue of Chowla's Theorem (`arXiv:2612.06904`, Cycle #1351)

- **Date:** 2026-12-07
- **Paper:** *A restricted sumset analogue of Chowla's theorem*, `arXiv:2612.06904` (`math.NT/math.CO`)
- **Contribution:** [#15196 — `contributions/2026-12-07_restricted_chowla_sumset/NOTE.md`](../contributions/2026-12-07_restricted_chowla_sumset/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16273` | **Lemma ID:** `LEM-2026-12-07-333316710`
- **Verification:** **CLEAN PASS** — 31869/31869 exhaustive cyclic group restricted sumset, Chowla, & Kneser checks pass (SHA-256 `704a4414a1cc7e59c72db05277dbe762d9712a490e5ebbfcf91d900f914881f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified Chowla |A+B| >= min(m,|A|+|B|-1), prime restricted sumset |A +_hat B| >= min(p,|A|+|B|-2), and composite bound min(m,|A|+|B|-2-eps(B)) across m in {5..10}.
- Exhibited sharp composite eps(B)=1 witness B={0,1,5} <= Z_8 (all nonzeros coprime to 8 yet 2*1 = 2*5 mod 8).
- Verified Kneser stabilizer lower bound |A+B| >= |A+H| + |B+H| - |H| systematically across slices.
