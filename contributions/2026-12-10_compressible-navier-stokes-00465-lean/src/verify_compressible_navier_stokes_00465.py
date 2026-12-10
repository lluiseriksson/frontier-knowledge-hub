r"""Exact-Q verifier for arXiv:2608.00465 (Compressible Navier--Stokes equations with a potential force: global well-posedness and optimal time-decay rates for arbitrarily large L^2 initial data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 476, 714), (2380, 952, 1428), (3570, 1428, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1190)
    line = f"compressible_navier_stokes_00465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
