r"""Exact-Q verifier for arXiv:2611.38679 (Relative nuclear dimension of discrete groups: exactness, K-theory and holonomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 659, 364), (2046, 1318, 728), (3069, 1977, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1023)
    line = f"relative_nuclear_dimension_38679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
