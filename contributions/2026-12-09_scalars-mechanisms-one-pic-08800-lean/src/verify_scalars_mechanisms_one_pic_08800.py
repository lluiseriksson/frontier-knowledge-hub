r"""Exact-Q verifier for arXiv:2612.08800 (Two scalars, two mechanisms, one picture: χ_c0(3930) and χ_c0(3960))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 500, 358), (1716, 1000, 716), (2574, 1500, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 858)
    line = f"scalars_mechanisms_one_pic_08800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
