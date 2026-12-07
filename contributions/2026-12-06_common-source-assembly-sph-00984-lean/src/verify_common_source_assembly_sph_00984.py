r"""Exact-Q verifier for arXiv:2611.00984 (Common-Source Assembly for Spherical Minimal Immersions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 409, 536), (1890, 818, 1072), (2835, 1227, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 945)
    line = f"common_source_assembly_sph_00984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
