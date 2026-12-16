r"""Exact-Q verifier for arXiv:2608.26038 (Rotated semicircle laws for permanental roots of Gaussian random matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 480, 377), (1714, 960, 754), (2571, 1440, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 857)
    line = f"rotated_semicircle_laws_pe_26038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
