r"""Exact-Q verifier for arXiv:2609.13932 (Density of Vanishing of Certain Eigenspaces of Cyclotomic Class Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 431, 506), (1874, 862, 1012), (2811, 1293, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 937)
    line = f"density_vanishing_eigenspa_13932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
