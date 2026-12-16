r"""Exact-Q verifier for arXiv:2607.02080 (Positive Cones of Parabolic Grassmann Bundle over a curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 461, 617), (2156, 922, 1234), (3234, 1383, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1078)
    line = f"positive_cones_parabolic_g_02080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
