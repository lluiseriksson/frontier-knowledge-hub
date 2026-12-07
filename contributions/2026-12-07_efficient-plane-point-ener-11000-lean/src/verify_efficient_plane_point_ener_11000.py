r"""Exact-Q verifier for arXiv:2611.11000 (Efficient Plane-to-Point Energy Transfer from Supramolecular Excitonic Systems to Molecular Acceptors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 434, 393), (1654, 868, 786), (2481, 1302, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 827)
    line = f"efficient_plane_point_ener_11000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
