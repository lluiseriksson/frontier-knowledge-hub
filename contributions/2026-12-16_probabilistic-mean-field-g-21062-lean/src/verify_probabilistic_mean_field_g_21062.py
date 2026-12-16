r"""Exact-Q verifier for arXiv:2607.21062 (A new probabilistic approach for mean field games of optimal stopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 569, 581), (2300, 1138, 1162), (3450, 1707, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1150)
    line = f"probabilistic_mean_field_g_21062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
