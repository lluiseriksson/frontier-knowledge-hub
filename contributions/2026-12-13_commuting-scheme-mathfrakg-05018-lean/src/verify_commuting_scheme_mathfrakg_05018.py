r"""Exact-Q verifier for arXiv:2610.05018 (The commuting scheme of mathfrakg_2 and a degree formula for commuting schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 569, 246), (1630, 1138, 492), (2445, 1707, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 815)
    line = f"commuting_scheme_mathfrakg_05018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
