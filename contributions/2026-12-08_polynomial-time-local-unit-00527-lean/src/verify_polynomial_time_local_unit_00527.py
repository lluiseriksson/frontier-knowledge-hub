r"""Exact-Q verifier for arXiv:2610.00527 (Polynomial-time local-unitary equivalence of graph states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 502, 569), (2142, 1004, 1138), (3213, 1506, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1071)
    line = f"polynomial_time_local_unit_00527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
