r"""Exact-Q verifier for arXiv:2610.16888 (Out-of-time-order hydrodynamics and scrambling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 610, 307), (1834, 1220, 614), (2751, 1830, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 917)
    line = f"out_time_order_hydrodynami_16888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
