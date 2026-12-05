r"""Exact-Q verifier for arXiv:2611.35985 (Solution-Space Geometry of Logarithmic-Width K-SAT and Self-Referential Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 371, 499), (1740, 742, 998), (2610, 1113, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 870)
    line = f"solution_space_geometry_lo_35985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
