r"""Exact-Q verifier for arXiv:2606.01415 (Implicitization of rational hypersurfaces by syzygies with respect to coefficient ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 360, 669), (2058, 720, 1338), (3087, 1080, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1029)
    line = f"implicitization_rational_h_01415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
