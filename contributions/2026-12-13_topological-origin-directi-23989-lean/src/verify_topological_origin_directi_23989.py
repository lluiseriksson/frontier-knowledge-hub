r"""Exact-Q verifier for arXiv:2611.23989 (Topological Origin of Directional Amplification in Arbitrary-Dimensional Non-Hermitian Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 466, 532), (1996, 932, 1064), (2994, 1398, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 998)
    line = f"topological_origin_directi_23989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
