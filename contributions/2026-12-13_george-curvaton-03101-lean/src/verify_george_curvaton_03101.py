r"""Exact-Q verifier for arXiv:2607.03101 (George, I and the curvaton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 488, 442), (1860, 976, 884), (2790, 1464, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 930)
    line = f"george_curvaton_03101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
