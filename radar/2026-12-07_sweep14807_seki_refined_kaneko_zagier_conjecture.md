# Sweep #14807 — Seki (arXiv:2611.24933): Refined Kaneko-Zagier Conjecture & Zhao Basis mod p^n (`arXiv:2611.24933`, Cycle #1250)

- **Date:** 2026-12-07
- **Paper:** *On the refined Kaneko-Zagier conjecture*, `arXiv:2611.24933` (`math.NT`)
- **Contribution:** [#13844 — `contributions/2026-12-07_seki_refined_kaneko_zagier_conjecture/NOTE.md`](../contributions/2026-12-07_seki_refined_kaneko_zagier_conjecture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14837` | **Lemma ID:** `LEM-2026-12-07-333316609`
- **Verification:** **CLEAN PASS** — verify_seki_refined_kaneko_zagier_conjecture.py PASS 261/261 + SekiRefinedKanekoZagier.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `245de0a3a2e076176a814cf92605a69879a52b1d2e38b48cd64667d0a786e937`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact equality #I_k^Z == d_{k-3} up to k=22, Padovan recurrence (1-X^2-X^3)^-1, and non-negative relation space dimensions dim R_k^{(n)} for n<=6, k<=15.
Checked exact modular harmonic sums zeta_{<p}(k) mod p^3 for p in {5,7,11,13}, confirming Wolstenholme vanishing, depth-2 t-adic reversal with binomial weights b(k,l), and stuffle identities.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for Padovan <= 2^k, closed H_k^{(n)} sum, cumulative sum bound zhaoSum <= dimH, and dim R_k^{(n)} increment identity.
