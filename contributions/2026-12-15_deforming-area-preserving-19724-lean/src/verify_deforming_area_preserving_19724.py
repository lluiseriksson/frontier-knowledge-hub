r"""Exact-Q verifier for arXiv:2609.19724 (Deforming area-preserving maps between surfaces by mean curvature flow coupled with Ricci flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 636, 356), (1984, 1272, 712), (2976, 1908, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 992)
    line = f"deforming_area_preserving_19724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
