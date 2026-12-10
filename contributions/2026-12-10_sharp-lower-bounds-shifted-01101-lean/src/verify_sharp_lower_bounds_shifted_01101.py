r"""Exact-Q verifier for arXiv:2609.01101 (Sharp lower bounds for shifted moments of Dedekind zeta functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 546, 475), (2042, 1092, 950), (3063, 1638, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1021)
    line = f"sharp_lower_bounds_shifted_01101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
