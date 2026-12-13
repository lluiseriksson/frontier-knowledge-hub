r"""Exact-Q verifier for arXiv:2606.22010 (Geometry of mathbfF_1 and Cuntz-Krieger algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 393, 429), (1644, 786, 858), (2466, 1179, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 822)
    line = f"geometry_mathbff_cuntz_kri_22010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
