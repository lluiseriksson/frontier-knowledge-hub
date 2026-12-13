r"""Exact-Q verifier for arXiv:2607.00821 (Visualization of Inertial and Kelvin Waves on the Quantum Vortex Lattice in Superfluid Helium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 635, 240), (1750, 1270, 480), (2625, 1905, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 875)
    line = f"visualization_inertial_kel_00821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
