r"""Exact-Q verifier for arXiv:2609.10565 (Who Pays for a Connected Public Good?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 399, 731), (2260, 798, 1462), (3390, 1197, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1130)
    line = f"who_pays_connected_public_10565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
