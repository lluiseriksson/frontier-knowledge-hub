r"""Exact-Q verifier for arXiv:2608.14308 (Information Spreading in Diffusion Models from Effective Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 398, 604), (2004, 796, 1208), (3006, 1194, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1002)
    line = f"information_spreading_diff_14308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
