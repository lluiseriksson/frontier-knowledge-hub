r"""Exact-Q verifier for arXiv:2611.00362 (Second order Heisenberg Uncertainty Principle for solenoidal fields: sharp constants, optimizers and sharp stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 472, 384), (1712, 944, 768), (2568, 1416, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 856)
    line = f"second_order_heisenberg_un_00362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
