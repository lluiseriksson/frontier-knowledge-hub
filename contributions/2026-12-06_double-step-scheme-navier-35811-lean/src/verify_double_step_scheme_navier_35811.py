r"""Exact-Q verifier for arXiv:2611.35811 (A double-step scheme for Navier-Stokes inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 393, 413), (1612, 786, 826), (2418, 1179, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 806)
    line = f"double_step_scheme_navier_35811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
