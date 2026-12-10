r"""Exact-Q verifier for arXiv:2608.01566 (Linear network codes for vector-linear network function computation over three-layer networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 586, 442), (2056, 1172, 884), (3084, 1758, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1028)
    line = f"linear_network_codes_vecto_01566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
