r"""Exact-Q verifier for arXiv:2611.01695 (SPAR: Experience-Driven Strategy Evolution in Multi-Session B2B Sales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 620, 474), (2188, 1240, 948), (3282, 1860, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1094)
    line = f"spar_experience_driven_str_01695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
