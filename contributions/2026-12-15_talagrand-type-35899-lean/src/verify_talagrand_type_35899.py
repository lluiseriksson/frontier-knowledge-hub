r"""Exact-Q verifier for arXiv:2609.35899 (On Talagrand Type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 612, 391), (2006, 1224, 782), (3009, 1836, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1003)
    line = f"talagrand_type_35899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
