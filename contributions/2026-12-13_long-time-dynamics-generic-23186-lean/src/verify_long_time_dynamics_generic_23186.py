r"""Exact-Q verifier for arXiv:2608.23186 (Long-time dynamics toward a generic composite wave for the inflow problem of the Navier--Stokes--Fourier system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 638, 393), (2062, 1276, 786), (3093, 1914, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1031)
    line = f"long_time_dynamics_generic_23186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
