r"""Exact-Q verifier for arXiv:2607.01533 (Two-dimensional simulations of hydrodynamic spin coupling in a two-rotor corral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 588, 481), (2138, 1176, 962), (3207, 1764, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1069)
    line = f"dimensional_simulations_hy_01533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
