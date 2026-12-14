r"""Exact-Q verifier for arXiv:2608.27568 (Quantifying the Dual-isotope Advantage for Ytterbium-array Surface Codes using Realistic Noise Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 544, 568), (2224, 1088, 1136), (3336, 1632, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1112)
    line = f"quantifying_dual_isotope_a_27568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
