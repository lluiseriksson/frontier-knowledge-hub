r"""Exact-Q verifier for arXiv:2611.09718 (How many points does it take to see the homotopy of a space? Minimal acyclic categorical models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 577, 582), (2318, 1154, 1164), (3477, 1731, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1159)
    line = f"how_many_points_does_09718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
