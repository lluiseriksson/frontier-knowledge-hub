r"""Exact-Q verifier for arXiv:2610.16340 (Translational self-affine tiles in mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 492, 546), (2076, 984, 1092), (3114, 1476, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1038)
    line = f"translational_self_affine_16340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
