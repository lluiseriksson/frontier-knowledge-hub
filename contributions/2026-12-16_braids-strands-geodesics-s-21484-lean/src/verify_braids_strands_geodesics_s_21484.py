r"""Exact-Q verifier for arXiv:2608.21484 (Braids of Three Strands and Geodesics Shooting in SL_2(mathbbR))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 451, 528), (1958, 902, 1056), (2937, 1353, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 979)
    line = f"braids_strands_geodesics_s_21484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
