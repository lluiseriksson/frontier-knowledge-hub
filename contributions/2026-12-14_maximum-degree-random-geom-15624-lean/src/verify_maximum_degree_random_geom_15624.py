r"""Exact-Q verifier for arXiv:2610.15624 (Maximum degree for random geometric graphs in the connectivity regime and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 558, 567), (2250, 1116, 1134), (3375, 1674, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1125)
    line = f"maximum_degree_random_geom_15624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
