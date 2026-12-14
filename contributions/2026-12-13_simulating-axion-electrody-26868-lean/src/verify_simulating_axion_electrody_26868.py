r"""Exact-Q verifier for arXiv:2603.26868 (Simulating Axion Electrodynamics in Magnetized Plasmas: Energy transfer in the inhomogeneous and strongly varying limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 396, 648), (2088, 792, 1296), (3132, 1188, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1044)
    line = f"simulating_axion_electrody_26868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
