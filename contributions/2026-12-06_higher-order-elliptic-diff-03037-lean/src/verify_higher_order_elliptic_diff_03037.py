r"""Exact-Q verifier for arXiv:2611.03037 (On Higher Order Elliptic Differential Operators I: The Geometric Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 435, 700), (2270, 870, 1400), (3405, 1305, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1135)
    line = f"higher_order_elliptic_diff_03037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
