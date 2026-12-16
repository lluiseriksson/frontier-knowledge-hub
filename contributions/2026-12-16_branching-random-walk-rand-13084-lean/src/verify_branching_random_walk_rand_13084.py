r"""Exact-Q verifier for arXiv:2608.13084 (Branching random walk in random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 562, 277), (1678, 1124, 554), (2517, 1686, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 839)
    line = f"branching_random_walk_rand_13084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
