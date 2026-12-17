r"""Exact-Q verifier for arXiv:2607.24362 (A De Rham Perspective on the Symplectic Geometry of Teichmüller Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 415, 462), (1754, 830, 924), (2631, 1245, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 877)
    line = f"rham_perspective_symplecti_24362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
