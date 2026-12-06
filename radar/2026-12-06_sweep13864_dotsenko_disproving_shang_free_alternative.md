# Sweep #13864 — Dotsenko (arXiv:2503.16074): Disproof of Shang's Conjecture on Free Alternative Algebras (`arXiv:2503.16074`, Cycle #1197)

- **Date:** 2026-12-06
- **Paper:** *On the conjecture of Shang about free alternative algebras*, `arXiv:2503.16074` (`math.KT`)
- **Contribution:** [#12951 — `contributions/2026-12-06_dotsenko_disproving_shang_free_alternative/NOTE.md`](../contributions/2026-12-06_dotsenko_disproving_shang_free_alternative/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13894` | **Lemma ID:** `LEM-2026-12-06-333316556`
- **Verification:** **CLEAN PASS** — verify_dotsenko_disproving_shang_free_alternative.py PASS 618/618 + DotsenkoShangAltDisproof.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `15fbf7aac722c5fa216b0991936c8d13f86a0a5dee260669af70cf98798a8013`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed integral Cayley-Dickson octonions over Z^8 and checked all 512 basis triples for S_3 associator skew-symmetry and cyclic ABG inner derivation identities plus Leibniz derivations.
Verified exact sl_3 Weyl dimension formula dim L(p, q) = (p+1)(q+1)(p+q+2)/2 across all 100 weights (0 <= p, q <= 9) alongside Dotsenko's sharp degree counterexample bounds.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving universal evenness of (p+1)(q+1)(p+q+2), exact sl_3 Weyl symmetry and positivity, ABG dimension additivity, and degree bounds.
