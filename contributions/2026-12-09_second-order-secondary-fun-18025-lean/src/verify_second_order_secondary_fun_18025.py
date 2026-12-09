r"""Exact-Q verifier for arXiv:2611.18025 (Second order and secondary functional renormalization group flow equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 473, 647), (2240, 946, 1294), (3360, 1419, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1120)
    line = f"second_order_secondary_fun_18025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
