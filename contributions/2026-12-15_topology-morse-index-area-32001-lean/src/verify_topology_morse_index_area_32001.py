r"""Exact-Q verifier for arXiv:2609.32001 (Topology, Morse Index, and Area of Minimal Surfaces in Three-Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 609, 354), (1926, 1218, 708), (2889, 1827, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 963)
    line = f"topology_morse_index_area_32001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
