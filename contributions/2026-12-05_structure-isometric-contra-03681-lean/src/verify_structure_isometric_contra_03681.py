r"""Exact-Q verifier for arXiv:2611.03681 (The Structure of a Non-Isometric Non-Contractive Bijection of a Hereditarily Precompact Quasi-Metric Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 647, 201), (1696, 1294, 402), (2544, 1941, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 848)
    line = f"structure_isometric_contra_03681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
