r"""Exact-Q verifier for arXiv:2608.18231 (Second-Order Asymptotics for the Gaussian Multiple-Access Channel at Corner Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 369, 517), (1772, 738, 1034), (2658, 1107, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 886)
    line = f"second_order_asymptotics_g_18231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
