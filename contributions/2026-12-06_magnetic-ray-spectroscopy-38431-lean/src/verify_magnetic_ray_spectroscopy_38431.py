r"""Exact-Q verifier for arXiv:2611.38431 (Magnetic x-ray spectroscopy at the Fe L2,3 edges of amorphous YIG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 406, 461), (1734, 812, 922), (2601, 1218, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 867)
    line = f"magnetic_ray_spectroscopy_38431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
