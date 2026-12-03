# Measures with (Nearly) Rajchman Fourier Transform: Constructive Lean 4 Universal Z_4 Wiener's Lemma Parseval Identity, Universal Dirac-Atom Fourier Mean Isolation & Zero-Axiom [] Dirac-vs-Haar Decay Kernel

- **Original Paper:** Emily R. Korfanty, [arXiv:2612.04078](https://arxiv.org/abs/2612.04078)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68dca075dcd2a917`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rajchman_fourier_wiener_lemma.py`](src/verify_rajchman_fourier_wiener_lemma.py), [`lean/RajchmanFourierWienerLemma.lean`](lean/RajchmanFourierWienerLemma.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emily R. Korfanty ([arXiv:2612.04078](https://arxiv.org/abs/2612.04078), *Measures with (nearly) Rajchman Fourier transform*) extends Rajchman measure theory to infinite measures on LCA groups and characterizes measures whose Fourier transform is Rajchman plus a Dirac mass at the origin.

## Our Verified Contribution

1. **Universal `Z_4` Wiener's Lemma Parseval Identity `sum |mu_hat(k)|^2 = 4 * sum |mu(x)|^2`, Universal Dirac-Atom Fourier Average Isolation `sum Re(mu_hat(k)) = 4 * mu(0)` & Zero-Axiom `[]` Pure-Dirac vs Haar-Rajchman Decay Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact atomic-mass detection via Fourier means.
2. **`Z_4` Wiener's Lemma (Dirac, Haar, Mixed, Signed), `Z_4..Z_32` Haar `1/N` Decay & Dirac-Plus-Rajchman Recovery Audit (Python `0/0/0`):** certifies exact rational Fourier energy identities.
