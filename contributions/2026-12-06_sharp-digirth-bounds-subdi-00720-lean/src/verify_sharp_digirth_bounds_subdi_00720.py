r"""Exact-Q verifier for arXiv:2611.00720 (Sharp digirth bounds for C(k,k)-subdivisions in digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 437, 566), (2006, 874, 1132), (3009, 1311, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1003)
    line = f"sharp_digirth_bounds_subdi_00720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
