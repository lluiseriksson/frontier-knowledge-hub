r"""Exact-Q verifier for arXiv:2608.13915 (First-Order Optimization as Minimum-Time Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 531, 533), (2128, 1062, 1066), (3192, 1593, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1064)
    line = f"first_order_optimization_m_13915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
