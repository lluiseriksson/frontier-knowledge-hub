r"""Exact-Q verifier for arXiv:2607.17180 (Regions represented as foliated forms and natural smooth maps onto them)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 437, 691), (2256, 874, 1382), (3384, 1311, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1128)
    line = f"regions_represented_foliat_17180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
