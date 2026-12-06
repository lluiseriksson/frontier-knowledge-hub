# Sweep #13875 — Suarez-Alvarez (arXiv:2502.04546): Nakayama Automorphism Triviality on Hochschild Cohomology (`arXiv:2502.04546`, Cycle #1208)

- **Date:** 2026-12-06
- **Paper:** *The action of the Nakayama automorphism of a Frobenius algebra on Hochschild cohomology*, `arXiv:2502.04546` (`math.KT`)
- **Contribution:** [#12962 — `contributions/2026-12-06_suarez_alvarez_nakayama_automorphism_hochschild/NOTE.md`](../contributions/2026-12-06_suarez_alvarez_nakayama_automorphism_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13905` | **Lemma ID:** `LEM-2026-12-06-333316567`
- **Verification:** **CLEAN PASS** — verify_suarez_alvarez_nakayama_automorphism_hochschild.py PASS 324/324 + SuarezAlvarezNakayamaHochschild.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `51fb5374b8b1b6a04dc711c59e3addb329b4fcb2273805bb73e7ac879545fa2e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Frobenius form invariance <a, b> = <b, sigma(a)>, algebra homomorphism laws, and central fixity sigma(z) = z on A_q across rational parameters q in {-1, 2, 3/2, -2/3}.
Confirmed conjugation invariance sigma o D_{u,v} o sigma^{-1} = D_{u,v} on Euler outer derivations and zero inner-derivation trace.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving q*r=1 Nakayama pairing swap, central element invariance, sigma algebra homomorphism axioms, and Euler derivation Leibniz and sigma-commutation laws.
