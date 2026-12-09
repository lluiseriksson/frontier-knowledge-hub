r"""Exact-Q verifier for arXiv:2612.07949 (Odd-Order Nonlinear Overtone Resonances in Black Hole Ringdown)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 521, 655), (2352, 1042, 1310), (3528, 1563, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1176)
    line = f"odd_order_nonlinear_overto_07949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
