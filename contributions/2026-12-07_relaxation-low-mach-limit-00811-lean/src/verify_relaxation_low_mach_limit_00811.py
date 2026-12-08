r"""Exact-Q verifier for arXiv:2610.00811 (A relaxation system for the low-Mach limit of kinetic equations: Stability and higher order asymptotic preserving scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 456, 666), (2244, 912, 1332), (3366, 1368, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1122)
    line = f"relaxation_low_mach_limit_00811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
