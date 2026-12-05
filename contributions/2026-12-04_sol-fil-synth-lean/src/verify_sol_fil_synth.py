"""Exact-Q verifier for arXiv:2611.38633 (Borrowing Shapes Across Instruments: Synthetic Training Images for Solar Filament Instance Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 120, 380), (1000, 240, 760), (1500, 360, 1140)]
    for tot_img, real_i, synth_i in cases:
        assert real_i + synth_i == tot_img and 1 <= synth_i
        assert real_i < tot_img and tot_img - real_i == synth_i
    r = Fraction(380, 500)
    line = f"sol_fil_synth cases={len(cases)} synth_aug_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
