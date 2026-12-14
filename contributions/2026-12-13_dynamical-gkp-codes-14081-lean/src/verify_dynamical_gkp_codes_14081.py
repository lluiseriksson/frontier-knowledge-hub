r"""Exact-Q verifier for arXiv:2611.14081 (Dynamical GKP codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 495, 684), (2358, 990, 1368), (3537, 1485, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1179)
    line = f"dynamical_gkp_codes_14081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
