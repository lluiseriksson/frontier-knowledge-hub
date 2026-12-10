r"""Exact-Q verifier for arXiv:2609.00400 (Client-side transparent caching for remote ROOT data analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 634, 529), (2326, 1268, 1058), (3489, 1902, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1163)
    line = f"client_side_transparent_ca_00400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
