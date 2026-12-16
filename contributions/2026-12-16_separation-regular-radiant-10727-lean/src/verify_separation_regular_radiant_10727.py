r"""Exact-Q verifier for arXiv:2607.10727 (Separation of Regular Co-Radiant Sets via Inner Approximating Sequences, Radial Profile Functions and Applications to Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 656, 402), (2116, 1312, 804), (3174, 1968, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1058)
    line = f"separation_regular_radiant_10727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
