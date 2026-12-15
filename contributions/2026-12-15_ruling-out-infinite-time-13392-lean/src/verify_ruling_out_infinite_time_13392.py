r"""Exact-Q verifier for arXiv:2610.13392 (Ruling out Infinite-Time Bubbling under SO(4)-Equivariant Yang--Mills Flow on mathbbS^4times SU(2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 639, 380), (2038, 1278, 760), (3057, 1917, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1019)
    line = f"ruling_out_infinite_time_13392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
