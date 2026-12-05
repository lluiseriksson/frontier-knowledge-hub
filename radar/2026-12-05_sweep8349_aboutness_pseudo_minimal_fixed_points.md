# Sweep #8349 — KFmu-ID1-KPs Synonymy & Intrinsic Fixed Points (`arXiv:2611.37913`, Cycle #568)

- **Date:** 2026-12-05
- **Paper:** *Aboutness without categoricity. On pseudo-minimal and pseudo-intrinsic fixed points.*, `arXiv:2611.37913` (`Formal Truth Theories / Mathematical Logic / Admissible Set Theory`)
- **Contribution:** [#8065 — `contributions/2026-12-05_aboutness_pseudo_minimal_fixed_points/NOTE.md`](../contributions/2026-12-05_aboutness_pseudo_minimal_fixed_points/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8379` | **Lemma ID:** `LEM-2026-12-05-333315928`
- **Verification:** **CLEAN PASS** — verify_aboutness_pseudo_minimal_fixed_points.py + AboutnessPseudoMinimalFixedPoints.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `eede11be981f742007d58080c60ad41212846421a5f6839a9f0a1cafb0ba33b6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively verified Cor. crl_UP-dense and Lem. le_incons-grounded across 1024 Strong Kleene subsets: UP(X) preserves consistency and reaches least fixed points for all consistent K-dense seeds.
Constructed the explicit Prop. pr_UPofTF-teller / Cor. crl_int-closed counterexample Z = {0!=0 v not_delta}: UP(Z) is consistent K-closed yet incompatible with intrinsic fixed points containing delta.
Verified the strictly descending tree isomorphism T(A) -> A across all 32 subsets of {0..4}, Tab. 1 (+1) complexity jump into KP_s, and flagged 5 minor LaTeX/citation slips in arXiv.tex (ll. 528, 1499, 1724, 1938, 2044, 2051).
