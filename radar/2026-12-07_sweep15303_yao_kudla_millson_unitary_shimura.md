# Sweep #15303 — Injectivity of Kudla-Millson Lift on Unitary Shimura Varieties (`arXiv:2611.21692`, Cycle #1301)

- **Date:** 2026-12-07
- **Paper:** *The injectivity of the Kudla--Millson lift on unitary Shimura varieties*, `arXiv:2611.21692` (`math.NT`)
- **Contribution:** [#14305 — `contributions/2026-12-07_yao_kudla_millson_unitary_shimura/NOTE.md`](../contributions/2026-12-07_yao_kudla_millson_unitary_shimura/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15333` | **Lemma ID:** `LEM-2026-12-07-333316660`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`26/26` exact-Q checks, SHA-256 `e318e1cd...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `e318e1cd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 26 exact rational checks on O_K^* averaging projectors P_U for general imaginary quadratic fields vs Q(i) and Q(sqrt(-3)), confirming idempotence and kernel vectors.
Checked 2U even unimodular hyperbolic Gram matrices and finite Schwartz quadratic form symmetries mod p.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving C_4 order-4 averaging identities, (4*P_4)^2 = 4*(4*P_4), kernel annihilators, and 2U unimodularity.
