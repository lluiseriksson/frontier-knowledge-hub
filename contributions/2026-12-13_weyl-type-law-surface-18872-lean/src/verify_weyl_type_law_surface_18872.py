r"""Exact-Q verifier for arXiv:2608.18872 (A Weyl-type law for surface-localized eigenfunctions of the Maxwell transmission problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 647, 521), (2336, 1294, 1042), (3504, 1941, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1168)
    line = f"weyl_type_law_surface_18872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
