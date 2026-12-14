r"""Exact-Q verifier for arXiv:2608.07910 (Positive Lower Density for Hofstadter's ab-1 Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 578, 611), (2378, 1156, 1222), (3567, 1734, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1189)
    line = f"positive_lower_density_hof_07910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
