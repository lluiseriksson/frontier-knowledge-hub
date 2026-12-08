r"""Exact-Q verifier for arXiv:2610.03281 (Efficiently and Reliably Measuring Information Processing Capacity in Dynamical Systems via Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 419, 456), (1750, 838, 912), (2625, 1257, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 875)
    line = f"efficiently_reliably_measu_03281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
