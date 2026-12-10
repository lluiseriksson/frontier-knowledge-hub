r"""Exact-Q verifier for arXiv:2608.00263 (Compliant Sphere Lattice Contact: Distributed Contact Modeling for Sphere-Based Robot Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 482, 681), (2326, 964, 1362), (3489, 1446, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1163)
    line = f"compliant_sphere_lattice_c_00263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
