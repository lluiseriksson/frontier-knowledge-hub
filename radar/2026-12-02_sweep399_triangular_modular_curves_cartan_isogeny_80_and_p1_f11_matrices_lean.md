# Sweep #399 — Triangular Modular Curves & Cartan Isogeny: First-Principles Pure-Z Certification of M_0, R_0, h(R_0 R_0^T) = 6776 J_55 & [80] Quasi-Inverse in Lean 4 (`arXiv:2612.01909`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Devendra Tiwari ([arXiv:2612.01909](https://arxiv.org/abs/2612.01909))
- **Contribution:** `contributions/2026-12-02_triangular-modular-curves-cartan-isogeny-80-and-p1-f11-matrices-lean` (#381)
- **Verification:** Python `0/0/0` (`183aacdf1e219ab3`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **First-Principles Pure-`Z` Verification over `P^1(F_11)`:** constructs `M_0` (`12x66`) and the nonsplit-Cartan antipodal-involution matrix `R_0` (`55x66`), verifying `M_0 M_0^T = 10 I_12 + J_12`, `R_0 M_0^T = J_{55x12}`, exact `h(R_0 R_0^T) = 6776 * J_55` (`h(X)=(X-8)(X-2)(X^2-10X+5), h(0)=80`), exact nullities `(1, 20, 10, 24)`, and traces `tr(A^1..A^4) = (330, 3300, 47520, 988680)`.
  - **Constructive Lean 4 Formalization (`3/3`, `0 Classical.choice`, `1` axiom-free):** proves the exact integral quasi-inverse polynomial identity `X(210-121X+20X^2-X^3) + h(X) = 80` (`prop:cartan`), complementary Jacobian idempotent algebra (`prop:incidence`), and zero-axiom spectral/trace/genus certificate.
