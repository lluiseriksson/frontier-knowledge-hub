# Sweep #15769 — Primitive Dickson Polynomials D_n(x, a) - b (`arXiv:2612.07665`, Cycle #1322)

- **Date:** 2026-12-07
- **Paper:** *Primitive Polynomials over Finite Fields of the form D_n(x, a) - b*, `arXiv:2612.07665` (`math.NT`)
- **Contribution:** [#14747 — `contributions/2026-12-07_mcguire_dickson_primitive_polynomials/NOTE.md`](../contributions/2026-12-07_mcguire_dickson_primitive_polynomials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15799` | **Lemma ID:** `LEM-2026-12-07-333316681`
- **Verification:** **CLEAN PASS** — 114/114 exact Dickson polynomial, fibre, and finite-field primitive-order checks pass (SHA-256 `16ac6e05ed4d88a011919c47f5a81ec95d57fadda5566c59357bf419f62b951b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Dickson recurrence D_n(x,a) vs closed forms D_3, D_5, functional identity D_n(u+a/u,a)=u^n+a^n/u^n, and lem:fibres over F_13, F_17.
- Verified thm:main threshold: documented q < q_0(3) exceptions at q=5,7,13 and built primitive D_3(x,a)-b for all a != 0 over F_{11}, F_{17}, F_{19}, F_{23} and D_5 over F_{11}, F_{19}.
- Verified even-degree obstructions: D_{2k}(x,a) = D_k(x,a)^2 in char 2 and zero primitive D_4(x,a)-b over F_5.
