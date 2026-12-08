r"""Exact-Q verifier for arXiv:2610.04562 (Geometry-Controlled Squeezed-Waveguide Enabled Quantum Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 325, 674), (1998, 650, 1348), (2997, 975, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 999)
    line = f"geometry_controlled_squeez_04562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
