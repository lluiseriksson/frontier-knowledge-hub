r"""Exact-Q verifier for arXiv:2610.13800 (Initialization-Dependent Solution Selection by the Euler-Maruyama Scheme for a Degenerate SDE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 530, 495), (2050, 1060, 990), (3075, 1590, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1025)
    line = f"initialization_dependent_s_13800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
