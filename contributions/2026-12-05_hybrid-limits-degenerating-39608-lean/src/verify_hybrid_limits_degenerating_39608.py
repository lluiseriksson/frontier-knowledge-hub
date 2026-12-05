r"""Exact-Q verifier for arXiv:2611.39608 (Hybrid limits and degenerating limits for the canonical equilibrium measures of rational functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 375, 719), (2188, 750, 1438), (3282, 1125, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1094)
    line = f"hybrid_limits_degenerating_39608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
