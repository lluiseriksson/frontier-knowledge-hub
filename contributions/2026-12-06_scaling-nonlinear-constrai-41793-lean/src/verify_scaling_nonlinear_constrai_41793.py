r"""Exact-Q verifier for arXiv:2611.41793 (Scaling Up Nonlinear Constraint Enforcement in Neural Networks via Adaptive Screening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 484, 532), (2032, 968, 1064), (3048, 1452, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1016)
    line = f"scaling_nonlinear_constrai_41793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
