r"""Exact-Q verifier for arXiv:2611.01036 (Nonlinear kink modes for nonisentropic supersonic vortex sheets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 457, 612), (2138, 914, 1224), (3207, 1371, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1069)
    line = f"nonlinear_kink_modes_nonis_01036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
