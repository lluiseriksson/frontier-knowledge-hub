# Sweep #10903 — MU-Syntomic Cohomology of All E_1 BP<n> Forms, Height-3 K(BP<3>) & Redshift/Telescope/LQ (`arXiv:2602.14380`, Cycle #906)

- **Date:** 2026-12-06
- **Paper:** *Syntomic cohomology of truncated Brown-Peterson spectra*, `arXiv:2602.14380` (`Syntomic Cohomology, Truncated Brown-Peterson Spectra & Chromatic Redshift`)
- **Contribution:** [#10354 — `contributions/2026-12-06_ak_syntomic_bpn/NOTE.md`](../contributions/2026-12-06_ak_syntomic_bpn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10933` | **Lemma ID:** `LEM-2026-12-06-333316265`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ak_syntomic_bpn.py`, `-W error`, 381 exact bigraded MU-syntomic cohomology degree and chromatic redshift checks, sha256 `f35a8fba0055bf6b0b995a2233d4b0ee715a1c1072219768af7d6cf9edde4037`) + Lean 4.36.0 (`AkSyntomicBpn.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f35a8fba0055bf6b0b995a2233d4b0ee715a1c1072219768af7d6cf9edde4037`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal E_1 Redshift/Telescope/LQ (Theorem thm:main-qualitative-thm): resolves Hahn-Wilson qualitative conjectures for all E_1 MU-algebra forms (even non-E_2 Araki/Hazewinkel generators) at every prime p and height n >= -1.
- Explicit MU-syntomic computation (Theorem thm:main-computation): gives complete bigraded F_p[v_{n+1}]-module structure of mod (p,v_1..v_n) syntomic cohomology and first explicit K(BP<3>) at p >= 7.
