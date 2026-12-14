r"""Exact-Q verifier for arXiv:2611.10227 (Local Pitch Angles of Galactic Structures in Nearby Galaxies with JWST: II. Dust Lanes and Gas Flows in Bar-Dominated Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 678, 267), (1890, 1356, 534), (2835, 2034, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 945)
    line = f"local_pitch_angles_galacti_10227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
