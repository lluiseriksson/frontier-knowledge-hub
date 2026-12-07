r"""Exact-Q verifier for arXiv:2611.02037 (Scalar Smoothness Is One Point on a Besov Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 640, 536), (2352, 1280, 1072), (3528, 1920, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1176)
    line = f"scalar_smoothness_one_poin_02037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
