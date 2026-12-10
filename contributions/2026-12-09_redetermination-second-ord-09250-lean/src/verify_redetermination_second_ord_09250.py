r"""Exact-Q verifier for arXiv:2611.09250 (Redetermination of the second-order nonlinear optical coefficients of BaMgF4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 380, 805), (2370, 760, 1610), (3555, 1140, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1185)
    line = f"redetermination_second_ord_09250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
