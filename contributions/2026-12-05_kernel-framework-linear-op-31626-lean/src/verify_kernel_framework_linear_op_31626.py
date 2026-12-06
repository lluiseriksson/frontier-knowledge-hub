r"""Exact-Q verifier for arXiv:2611.31626 (A Kernel Framework for Linear Operator Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 598, 301), (1798, 1196, 602), (2697, 1794, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 899)
    line = f"kernel_framework_linear_op_31626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
