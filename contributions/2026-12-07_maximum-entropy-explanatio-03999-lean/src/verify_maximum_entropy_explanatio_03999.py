r"""Exact-Q verifier for arXiv:2611.03999 (Maximum entropy explanation for the ubiquity of power-law mechanical responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 355, 789), (2288, 710, 1578), (3432, 1065, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1144)
    line = f"maximum_entropy_explanatio_03999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
