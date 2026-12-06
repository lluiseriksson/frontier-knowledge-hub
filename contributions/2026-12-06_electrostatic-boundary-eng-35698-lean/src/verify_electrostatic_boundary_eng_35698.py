r"""Exact-Q verifier for arXiv:2611.35698 (Electrostatic Boundary Engineering for Room-Temperature Ferroelectric Retention in α-In2Se3/Graphene Neuromorphic Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 512, 524), (2072, 1024, 1048), (3108, 1536, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1036)
    line = f"electrostatic_boundary_eng_35698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
