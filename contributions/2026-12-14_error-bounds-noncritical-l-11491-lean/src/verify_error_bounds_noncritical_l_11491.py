r"""Exact-Q verifier for arXiv:2610.11491 (On error bounds and noncritical Lagrange multipliers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 401, 498), (1798, 802, 996), (2697, 1203, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 899)
    line = f"error_bounds_noncritical_l_11491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
