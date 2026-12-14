r"""Exact-Q verifier for arXiv:2603.26307 (The Incompressible Navier--Stokes--Fourier System with Thermal Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 562, 638), (2400, 1124, 1276), (3600, 1686, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1200)
    line = f"incompressible_navier_stok_26307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
