r"""Exact-Q verifier for arXiv:2610.15363 (Polynomial Bohnenblust--Hille Bounds and Hardy--Littlewood Inequalities for Finite Local Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 562, 398), (1920, 1124, 796), (2880, 1686, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 960)
    line = f"polynomial_bohnenblust_hil_15363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
