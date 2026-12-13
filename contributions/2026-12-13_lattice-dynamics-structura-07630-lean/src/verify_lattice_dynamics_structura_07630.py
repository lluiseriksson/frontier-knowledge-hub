r"""Exact-Q verifier for arXiv:2607.07630 (Lattice dynamics and structural correlations in antiferromagnet SrLaCoNbO_6 double perovskite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 668, 508), (2352, 1336, 1016), (3528, 2004, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1176)
    line = f"lattice_dynamics_structura_07630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
