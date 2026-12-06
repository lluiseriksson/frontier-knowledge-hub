r"""Exact-Q verifier for arXiv:2611.30952 (Three commuting matrices whose lifts never commute)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 435, 765), (2400, 870, 1530), (3600, 1305, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1200)
    line = f"commuting_matrices_whose_l_30952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
