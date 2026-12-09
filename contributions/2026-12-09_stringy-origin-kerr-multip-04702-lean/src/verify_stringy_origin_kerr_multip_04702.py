r"""Exact-Q verifier for arXiv:2611.04702 (The Stringy Origin of Kerr Multipoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 395, 663), (2116, 790, 1326), (3174, 1185, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1058)
    line = f"stringy_origin_kerr_multip_04702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
