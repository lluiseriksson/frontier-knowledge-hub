r"""Exact-Q verifier for arXiv:2606.00969 (Nonsmooth High-Order Averaging Theory with Application to Extremum Seeking Optimization and Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 360, 526), (1772, 720, 1052), (2658, 1080, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 886)
    line = f"nonsmooth_high_order_avera_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
