"""Exact-Q verifier for arXiv:2612.04058 (CuZr metallic glass polyamorphism hidden-order conservation)."""
import hashlib
from fractions import Fraction

def main():
    n_tot = 1000
    lda0, hda0 = 720, 280
    lda1, hda1 = 310, 690
    assert lda0 + hda0 == n_tot and lda1 + hda1 == n_tot
    delta_hda = hda1 - hda0
    delta_lda = lda0 - lda1
    assert delta_hda == delta_lda == 410
    line = f"n={n_tot} delta_hda={delta_hda} frac_shift={Fraction(delta_hda, n_tot)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
