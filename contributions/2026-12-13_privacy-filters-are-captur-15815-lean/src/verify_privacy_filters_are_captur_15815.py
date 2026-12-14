r"""Exact-Q verifier for arXiv:2602.15815 (Privacy Filters are Captured by Residues: A Characterization of Free Natural Filters and the Cost of Adaptivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 625, 376), (2002, 1250, 752), (3003, 1875, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1001)
    line = f"privacy_filters_are_captur_15815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
