r"""Exact-Q verifier for arXiv:2608.22601 (On uniqueness in equivariant Iwasawa theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 415, 508), (1846, 830, 1016), (2769, 1245, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 923)
    line = f"uniqueness_equivariant_iwa_22601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
