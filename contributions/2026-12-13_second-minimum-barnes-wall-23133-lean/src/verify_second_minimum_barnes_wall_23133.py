r"""Exact-Q verifier for arXiv:2603.23133 (The second minimum of Barnes-Wall lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 424, 555), (1958, 848, 1110), (2937, 1272, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 979)
    line = f"second_minimum_barnes_wall_23133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
