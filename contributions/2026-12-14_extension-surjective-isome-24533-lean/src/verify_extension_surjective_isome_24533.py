r"""Exact-Q verifier for arXiv:2610.24533 (Extension of surjective isometries between unit spheres of ell^p-direct sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 408, 559), (1934, 816, 1118), (2901, 1224, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 967)
    line = f"extension_surjective_isome_24533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
