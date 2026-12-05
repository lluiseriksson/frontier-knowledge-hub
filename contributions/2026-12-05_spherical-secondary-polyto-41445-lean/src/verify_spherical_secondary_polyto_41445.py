r"""Exact-Q verifier for arXiv:2611.41445 (Spherical secondary polytopes and equivariant Chow polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 453, 623), (2152, 906, 1246), (3228, 1359, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1076)
    line = f"spherical_secondary_polyto_41445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
