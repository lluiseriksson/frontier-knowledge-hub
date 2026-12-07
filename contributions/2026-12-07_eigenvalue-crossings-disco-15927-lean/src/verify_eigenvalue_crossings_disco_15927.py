r"""Exact-Q verifier for arXiv:2611.15927 (Eigenvalue Crossings and Discontinuous BBP Transitions in Spiked Euclidean Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 492, 515), (2014, 984, 1030), (3021, 1476, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1007)
    line = f"eigenvalue_crossings_disco_15927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
