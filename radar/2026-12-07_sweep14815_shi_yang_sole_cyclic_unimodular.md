# Sweep #14815 — Cyclic Z_{p^2} Unimodular Lattices (`arXiv:2611.24153`, Cycle #1258)

- **Date:** 2026-12-07
- **Paper:** *Cyclic Self-Dual Codes over Rings and Unimodular Lattices*, `arXiv:2611.24153` (`math.NT`)
- **Contribution:** [#13852 — `contributions/2026-12-07_shi_yang_sole_cyclic_unimodular/NOTE.md`](../contributions/2026-12-07_shi_yang_sole_cyclic_unimodular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14845` | **Lemma ID:** `LEM-2026-12-07-333316617`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`45/45` checks, split/coset Z_{p^2} codes & Type I norms, SHA-256 `5dcda97c...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `5dcda97c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified x^n-1 = FGH, F*=G, H*=H, Euclidean self-duality, |C|=p^n, and centered Euclidean minimum norms across split cases n | (p-1) for p in {5,7,11,13,29}.
Confirmed MDS properties of Res(C_E) and Tor(C_E) via P_E full-rank minor checks and verified Hensel lifting for the p=11, n=7 two-coset construction (n = 3 mod 4).
Formalized 20 zero-axiom Lean 4.36.0 theorems covering module rank 2d+(n-2d)=n, odd prime square Type I parity, MDS distance sum, and extremal bounds.
