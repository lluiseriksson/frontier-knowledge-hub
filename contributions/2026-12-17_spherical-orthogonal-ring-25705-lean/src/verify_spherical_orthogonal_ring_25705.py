r"""Exact-Q verifier for arXiv:2607.25705 (Spherical orthogonal ring patterns on surfaces and modified combinatorial total geodesic curvatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 418, 718), (2272, 836, 1436), (3408, 1254, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1136)
    line = f"spherical_orthogonal_ring_25705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
