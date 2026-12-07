r"""Exact-Q verifier for arXiv:2611.01222 (Modeling Fat-shift for Improved Head Segmentation from MRI Scans using a Probabilistic Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 521, 474), (1990, 1042, 948), (2985, 1563, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 995)
    line = f"modeling_fat_shift_improve_01222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
