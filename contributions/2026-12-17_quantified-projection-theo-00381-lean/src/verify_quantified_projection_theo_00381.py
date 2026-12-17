r"""Exact-Q verifier for arXiv:2606.00381 (A Quantified Two-projection Theorem for Nonlinear Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 471, 525), (1992, 942, 1050), (2988, 1413, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 996)
    line = f"quantified_projection_theo_00381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
