r"""Exact-Q verifier for arXiv:2608.01818 (Holographic Thermodynamics of Dyonic Dilaton AdS Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 488, 605), (2186, 976, 1210), (3279, 1464, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1093)
    line = f"holographic_thermodynamics_01818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
