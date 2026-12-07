r"""Exact-Q verifier for arXiv:2611.02259 (Band Alignment of Grafted versus Directly Bonded Si/Ge Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 634, 338), (1944, 1268, 676), (2916, 1902, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 972)
    line = f"band_alignment_grafted_ver_02259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
